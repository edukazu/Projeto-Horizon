import json
import os
import struct
import argparse
import hashlib
from pathlib import Path

# --- CONFIGURAÇÃO ---
# Mapeamos apenas o que vamos traduzir. O resto é tratado como Hex intocável.
STRUCT_MAP = {
    "CharactorContents": {"format": "<QQQ", "fields": ["id", "ptr_name", "ptr_desc"]},
    "GlossaryContents": {"format": "<QQQQQ", "fields": ["id", "ptr_name", "ptr_desc", "ptr_extra1", "ptr_extra2"]},
    "SeriesContents": {"format": "<QQQQ", "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]},
    "LogContents": {"format": "<QQQQ", "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]},
    "PreStoryMainContents": {"format": "<QQQ", "fields": ["id", "ptr_title", "ptr_text"]}
}

def readint(f, size): return int.from_bytes(f.read(size), 'little')
def writeint(f, val, size): f.write(val.to_bytes(size, 'little'))

def calculate_md5(filename):
    hash_md5 = hashlib.md5()
    with open(filename, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""): hash_md5.update(chunk)
    return hash_md5.hexdigest()

def read_string_from_heap(heap_bytes, rel_offset):
    if rel_offset < 0 or rel_offset >= len(heap_bytes): return ""
    end = heap_bytes.find(b'\x00', rel_offset)
    if end == -1: return heap_bytes[rel_offset:].decode("utf-8", errors="ignore")
    return heap_bytes[rel_offset:end].decode("utf-8", errors="ignore")

def extract(filename):
    print(f"🐢 [HexManager V2] Extraindo com Texto: {filename}")
    
    with open(filename, "rb") as f:
        if f.read(4) != b"#TBL": return print("❌ Inválido.")
        
        header_count = readint(f, 4)
        headers = []
        max_data_end = 0
        
        # 1. Mapear Headers
        for _ in range(header_count):
            name = f.read(64).replace(b"\0", b"").decode("utf-8")
            crc = readint(f, 4)
            start = readint(f, 4)
            length = readint(f, 4)
            count = readint(f, 4)
            headers.append({"name": name, "crc": crc, "start": start, "length": length, "count": count})
            if (start + length * count) > max_data_end: max_data_end = start + length * count
            
        print(f"   -> Heap inicia em: 0x{max_data_end:X}")
        
        # 2. Carregar Heap para Memória
        f.seek(max_data_end)
        heap_bytes = f.read()
        
        # 3. Processar Tabelas
        output = {"headers": headers, "data": []}
        
        for header in headers:
            f.seek(header["start"])
            block = {"name": header["name"], "entries": []}
            
            if header["name"] in STRUCT_MAP:
                block["type"] = "struct"
                schema = STRUCT_MAP[header["name"]]
                
                for _ in range(header["count"]):
                    raw = f.read(header["length"])
                    vals = struct.unpack(schema["format"], raw)
                    entry = {}
                    
                    # Processa campos
                    for i, field in enumerate(schema["fields"]):
                        val = vals[i]
                        if field.startswith("ptr_"):
                            # Salva Endereço Original E Texto
                            entry[field + "_addr"] = val
                            if val >= max_data_end:
                                entry[field + "_text"] = read_string_from_heap(heap_bytes, val - max_data_end)
                            else:
                                entry[field + "_text"] = "" # Null pointer ou inválido
                        else:
                            entry[field] = val
                    block["entries"].append(entry)
            else:
                block["type"] = "hex"
                for _ in range(header["count"]):
                    block["entries"].append(f.read(header["length"]).hex().upper())
            
            output["data"].append(block)

    # Salva JSON e Heap Original
    base_name = filename
    with open(base_name + ".json", "w", encoding="utf-8") as f: json.dump(output, f, indent=2, ensure_ascii=False)
    with open(base_name + ".heap", "wb") as f: f.write(heap_bytes)
    print(f"✅ Extraído: {base_name}.json (Com textos!)")

def insert(json_filename):
    print(f"🐢 [HexManager V2] Reconstruindo: {json_filename}")
    base_name = json_filename.replace(".json", "").replace(".tbl", "")
    heap_name = json_filename.replace(".json", ".heap").replace(".tbl", ".tbl") # Tenta achar o .heap
    if not os.path.exists(heap_name): heap_name = base_name + ".tbl.heap"
    
    with open(json_filename, "r", encoding="utf-8") as f: data = json.load(f)
    with open(heap_name, "rb") as f: original_heap = f.read()

    headers = data["headers"]
    blocks = data["data"]
    
    # Prepara Novo Heap (Começa com cópia do original para preservar ponteiros antigos)
    new_heap = bytearray(original_heap)
    # Cache para não duplicar strings novas iguais
    new_string_cache = {} 
    
    # Recalcula onde o heap começa no arquivo novo
    # (Assume que estrutura de headers/dados tem tamanho fixo igual ao original)
    # Calculamos baseado nos headers
    heap_start_addr = 0
    for h in headers:
        end = h["start"] + (h["length"] * h["count"])
        if end > heap_start_addr: heap_start_addr = end
    
    out_name = base_name + "_NEW.tbl"
    with open(out_name, "wb") as out:
        # 1. Escreve Header Global
        out.write(b"#TBL")
        writeint(out, len(headers), 4)
        for h in headers:
            out.write(h["name"].encode("utf-8").ljust(64, b'\x00'))
            writeint(out, h["crc"], 4)
            writeint(out, h["start"], 4)
            writeint(out, h["length"], 4)
            writeint(out, h["count"], 4)
            
        # 2. Escreve Dados e Atualiza Ponteiros
        for i, block in enumerate(blocks):
            h = headers[i]
            # Padding de alinhamento
            if out.tell() < h["start"]: out.write(b'\x00' * (h["start"] - out.tell()))
            
            if block["type"] == "struct":
                schema = STRUCT_MAP[block["name"]]
                for entry in block["entries"]:
                    vals = []
                    for field in schema["fields"]:
                        if field.startswith("ptr_"):
                            # Lógica Inteligente:
                            # 1. Pega texto do JSON
                            text = entry.get(field + "_text", "")
                            old_addr = entry.get(field + "_addr", 0)
                            
                            # 2. Verifica se o texto mudou em relação ao original
                            # (Lê o texto que estava no endereço antigo)
                            old_text_in_heap = ""
                            if old_addr >= heap_start_addr:
                                rel = old_addr - heap_start_addr
                                old_text_in_heap = read_string_from_heap(original_heap, rel)
                            
                            if text == old_text_in_heap:
                                # Se igual, MATÉM O PONTEIRO ORIGINAL (Zero alteração no arquivo)
                                vals.append(old_addr)
                            else:
                                # Se mudou, cria nova entrada no fim do heap
                                if text in new_string_cache:
                                    vals.append(new_string_cache[text])
                                else:
                                    new_offset = len(new_heap)
                                    new_abs_addr = heap_start_addr + new_offset
                                    new_heap.extend(text.encode("utf-8") + b'\x00')
                                    new_string_cache[text] = new_abs_addr
                                    vals.append(new_abs_addr)
                        else:
                            vals.append(entry[field])
                    out.write(struct.pack(schema["format"], *vals))
            else:
                for hex_str in block["entries"]:
                    out.write(bytes.fromhex(hex_str))
        
        # 3. Escreve Heap Final
        out.write(new_heap)

    print(f"✅ Arquivo Criado: {out_name}")
    if os.path.exists(base_name + ".tbl"):
        print(f"   MD5 Original: {calculate_md5(base_name + '.tbl')}")
        print(f"   MD5 Novo:     {calculate_md5(out_name)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["extract", "insert"])
    parser.add_argument("file")
    args = parser.parse_args()
    if args.mode == "extract": extract(args.file)
    else: insert(args.file)
    # python t_archive_hex_manager_v2.py extract nome_do_arquivo.tbl
    # python t_archive_hex_manager_v2.py insert nome_do_arquivo.json
    # O arquivo .heap é opcional para o insert, mas recomendado para preservar ponteiros originais quando possível.