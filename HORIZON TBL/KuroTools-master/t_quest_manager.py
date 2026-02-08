import json
import os
import struct
import argparse
from pathlib import Path
from typing import Union, List, Dict, Any

# Bibliotecas do ambiente (Reuso de Legado)
from lib.parser import readint
from lib.packer import writeint, writetext, writehex
from lib.crc32 import compute_crc32
try:
    from processcle import processCLE
    HAS_CLE = True
except ImportError:
    HAS_CLE = False

# --- Configuração dos Structs (O Mapa do Tesouro) ---
# Q = u64 (8 bytes), I = u32 (4 bytes), H = u16 (2 bytes), x = padding
# Definimos quais campos são ponteiros de texto ("ptr_") para o script extrair
STRUCT_MAP = {
    "QuestTitle": {
        "format": "<H6sQQQQQII24s", # Tamanho 80
        "fields": ["id", "pad1", "ptr_name", "ptr_desc", "flag_unk1", "ptr_loc", "ptr_client", "unk2", "reward", "pad_end"]
    },
    "QuestText": {
        "format": "<H6sQQQQ16s", # Tamanho 56
        "fields": ["id", "pad1", "ptr_text1", "ptr_text2", "flag_unk", "ptr_text3", "pad_end"]
    },
    "QuestReportMessage": {
        "format": "<QQ", # Tamanho 16
        "fields": ["id_64", "ptr_msg"]
    },
    "QuestCheckMessage": {
        "format": "<QQ", # Tamanho 16
        "fields": ["id_64", "ptr_msg"]
    }
}

# Headers que devem ser tratados como texto usando os structs acima
TEXT_HEADERS = list(STRUCT_MAP.keys())

def read_string_at(file, offset):
    """Lê uma string null-terminated em um offset absoluto com fallback de encoding."""
    if offset == 0:
        return ""
    pos_bkp = file.tell()
    file.seek(offset)
    chars = []
    while True:
        c = file.read(1)
        if c == b'\x00' or not c:
            break
        chars.append(c)
    file.seek(pos_bkp)
    
    raw_bytes = b"".join(chars)
    
    # 1. Tentativa Padrão: UTF-8 (Ouro)
    try:
        return raw_bytes.decode("utf-8")
    except UnicodeDecodeError:
        pass # Falhou? Tenta o próximo.
        
    # 2. Tentativa Legado: Shift-JIS (Prata - Comum em jogos Falcom)
    try:
        return raw_bytes.decode("cp932")
    except UnicodeDecodeError:
        pass 

    # 3. Último Recurso: Latin-1 (Bronze - Não quebra, mas pode mostrar caracteres estranhos)
    # Isso garante que a extração termine e você possa corrigir o texto no JSON manualmente.
    print(f"⚠️ [Aviso] Texto em offset {offset} tem codificação desconhecida. Forçando extração.")
    return raw_bytes.decode("latin-1", errors="replace")

def init_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Gerenciador Especialista para t_quest.tbl (Kai no Kiseki)"
    )
    parser.add_argument("mode", choices=["extract", "insert"], help="Modo: extract (tbl->json) ou insert (json->tbl)")
    parser.add_argument("file", help="Arquivo de entrada")
    return parser

def extract(name: Union[str, bytes, os.PathLike]):
    print(f"🐢 [Extração] Iniciando análise cirúrgica de: {name}")
    
    # 1. Preparação (Descriptografia se necessário)
    if HAS_CLE:
        with open(name, "rb") as f:
            magic = f.read(4)
        if magic != b"#TBL":
            print("🐢 [Info] Descriptografando arquivo...")
            with open(name, 'rb') as f: content = f.read()
            decrypted = processCLE(content)
            with open(name + ".temp", "w+b") as f: f.write(decrypted)
            processing_name = name + ".temp"
        else:
            processing_name = name
    else:
        processing_name = name

    try:
        with open(processing_name, "rb") as tbl_file:
            tbl_file.seek(0)
            if tbl_file.read(4) != b"#TBL":
                print("🚨 [Erro] Arquivo inválido (Magic incorreto).")
                return

            header_count = readint(tbl_file, 4)
            headers = []
            
            # Ler definições dos headers
            for _ in range(header_count):
                name_bytes = tbl_file.read(64).replace(b"\0", b"")
                header_name = name_bytes.decode("utf-8")
                _ = tbl_file.read(4) # CRC
                start = readint(tbl_file, 4)
                length = readint(tbl_file, 4)
                count = readint(tbl_file, 4)
                headers.append({"name": header_name, "length": length, "count": count, "start": start})

            output = {"headers": headers, "data": []}

            # Ler dados
            for header in headers:
                tbl_file.seek(header["start"])
                block_data = {"name": header["name"], "data": []}
                
                # Verifica se é um header mapeado para extração de texto
                if header["name"] in STRUCT_MAP:
                    schema = STRUCT_MAP[header["name"]]
                    struct_size = struct.calcsize(schema["format"])
                    
                    if header["length"] != struct_size:
                        print(f"⚠️ [Aviso] {header['name']}: Tamanho real ({header['length']}) != esperado ({struct_size}). Caindo para HEX.")
                        use_struct = False
                    else:
                        use_struct = True
                        header["schema_type"] = "struct_text" # Marca para o insert saber

                    if use_struct:
                        print(f"   -> Extraindo Texto (Struct): {header['name']}")
                        for _ in range(header["count"]):
                            raw_bytes = tbl_file.read(struct_size)
                            values = struct.unpack(schema["format"], raw_bytes)
                            
                            entry = {}
                            for i, field in enumerate(schema["fields"]):
                                val = values[i]
                                # Se o campo começa com 'ptr_', é um ponteiro para texto
                                if field.startswith("ptr_"):
                                    text = read_string_at(tbl_file, val)
                                    entry[field] = text # Salva o texto, não o número
                                    # entry[field + "_offset"] = val # Debug (opcional)
                                elif isinstance(val, bytes):
                                    entry[field] = val.hex() # Bytes para hex string
                                else:
                                    entry[field] = val
                            block_data["data"].append(entry)
                    else:
                        # Fallback Hex
                        for _ in range(header["count"]):
                            raw = tbl_file.read(header["length"])
                            block_data["data"].append({"data": raw.hex(' ').upper()})
                
                else:
                    # Hex Dump Padrão para headers desconhecidos/lógicos
                    print(f"   -> Preservando Dados (Hex): {header['name']}")
                    header["schema_type"] = "hex"
                    for _ in range(header["count"]):
                        raw = tbl_file.read(header["length"])
                        block_data["data"].append({"data": raw.hex(' ').upper()})

                output["data"].append(block_data)

        out_name = Path(name).stem + ".json"
        with open(out_name, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent="\t")
        print(f"🐢 [Sucesso] JSON gerado: {out_name}")

    finally:
        if processing_name != name and os.path.exists(processing_name):
            os.remove(processing_name)

def insert(name: Union[str, bytes, os.PathLike]):
    print(f"🐢 [Inserção] Reconstruindo TBL a partir de: {name}")
    
    with open(name, "r", encoding="utf-8") as f:
        json_data = json.load(f)

    # 1. Calcular tamanhos e offsets iniciais
    headers = json_data["headers"]
    data_blocks = json_data["data"]
    
    # O Header Section ocupa: 4 (Magic) + 4 (Count) + N * 80 (Header Def)
    header_section_size = 8 + len(headers) * 0x50
    current_data_offset = header_section_size
    
    # Lista para armazenar strings que serão escritas no heap
    # Mapeia: texto -> offset_futuro (ainda não sabemos o offset absoluto)
    string_heap = bytearray()
    string_map = {} # texto -> offset relativo ao inicio do heap

    def get_string_offset(text):
        if not text: return 0
        if text in string_map:
            return string_map[text] # Retorna offset relativo
        
        # Adiciona nova string
        encoded = text.encode("utf-8") + b'\x00'
        offset = len(string_heap)
        string_heap.extend(encoded)
        string_map[text] = offset
        return offset

    # Primeiro passo: Simular escrita para calcular offsets dos headers
    # Mas espere! Precisamos saber onde o HEAP começa para somar aos offsets relativos
    # Heap começa APÓS todos os blocos de dados.
    
    # Calcula tamanho total da área de dados
    total_data_size = 0
    for i, header in enumerate(headers):
        header["start"] = current_data_offset
        block_size = header["length"] * header["count"]
        total_data_size += block_size
        current_data_offset += block_size
    
    heap_start_offset = current_data_offset
    print(f"   -> Heap de Texto começará em: {heap_start_offset}")

    out_name = Path(name).stem + ".tbl"
    with open(out_name, "w+b") as out_file:
        # Escreve Cabeçalho
        out_file.write(b"#TBL")
        writeint(out_file, len(headers), 4)
        
        for header in headers:
            writetext(out_file, header["name"], padding=64)
            writeint(out_file, compute_crc32(header["name"]), 4)
            writeint(out_file, header["start"], 4)
            writeint(out_file, header["length"], 4)
            writeint(out_file, header["count"], 4)
            
        # Escreve Blocos de Dados
        for i, header in enumerate(headers):
            entries = data_blocks[i]["data"]
            schema_type = header.get("schema_type", "hex")
            
            if schema_type == "struct_text" and header["name"] in STRUCT_MAP:
                schema = STRUCT_MAP[header["name"]]
                
                for entry in entries:
                    pack_values = []
                    for field in schema["fields"]:
                        val = entry[field]
                        
                        if field.startswith("ptr_"):
                            # É um texto. Pegamos o offset relativo e somamos ao heap_start
                            rel_offset = get_string_offset(val)
                            abs_offset = heap_start_offset + rel_offset if val else 0
                            pack_values.append(abs_offset)
                        elif isinstance(val, str) and field.startswith("pad"):
                             # Padding vindo do JSON como hex string
                             pack_values.append(bytes.fromhex(val))
                        elif isinstance(val, str) and field == "pad1": # Caso específico
                             pack_values.append(bytes.fromhex(val))
                        else:
                             pack_values.append(val)
                    
                    packed_data = struct.pack(schema["format"], *pack_values)
                    out_file.write(packed_data)
            
            else:
                # Hex Dump
                for entry in entries:
                    writehex(out_file, entry["data"])
        
        # Escreve o Heap de Strings no final
        out_file.write(string_heap)
        
    print(f"🐢 [Sucesso] Novo TBL criado: {out_name}")

def main():
    parser = init_argparse()
    args = parser.parse_args()
    if args.mode == "extract":
        extract(args.file)
    else:
        insert(args.file)

if __name__ == "__main__":
    main()