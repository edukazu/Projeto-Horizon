import json
import os
from pathlib import Path
from typing import Union
import argparse
from lib.packer import pack_data, writehex, writeint, writetext
from lib.parser import get_size_from_schema
from lib.crc32 import compute_crc32

def init_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        usage="%(prog)s [OPTION] [FILE]...",
        description="Compiles a json file into tbl (Horizon Fixed Version)."
    )
    parser.add_argument(
        "-v", "--version", action="version",
        version=f"{parser.prog} version 1.2 (Schema Fix)"
    )
    parser.add_argument('file')
    return parser

def pack(name: Union[str, bytes, os.PathLike]) -> None:
    filename = Path(name).stem
    
    print(f"🐢 Lendo JSON: {name}...")
    with open(name, "r", encoding="utf-8") as inputfile:
        data = json.load(inputfile)
    
    # --- PASSO 1: PREPARAÇÃO E RECÁLCULO DE OFFSETS ---
    # Calcula onde terminam os cabeçalhos (Header Block)
    header_block_size = 8 + len(data["headers"]) * 0x50
    current_table_offset = header_block_size
    
    print("🐢 Recalculando endereços de memória (Offsets)...")
    
    for i, header in enumerate(data["headers"]):
        all_header_data = data["data"][i]["data"]
        header["count"] = len(all_header_data)

        # Variáveis para armazenar o schema
        schema_content = None      # Dicionário de campos (para o packer)
        full_schema_obj = None     # Objeto completo (para o parser de tamanho)
        
        # Caso 1: Tabela sem Schema ou marcada como Hex (ex: QuestTitle)
        if "schema" not in header or header["schema"] == "data_schema":
            if len(all_header_data) > 0:
                # Calcula tamanho baseado no primeiro item Hex
                if "data" in all_header_data[0]:
                    header["length"] = len(bytes.fromhex(all_header_data[0]["data"]))
                else:
                    # Se não tem hex data, assume 0 ou tenta inferir
                    header["length"] = 0 
            else:
                header["length"] = 0
            schema_content = {"data": "hex"}
            print(f"   -> [{header['name']}] Modo: HEX BRUTO (Tamanho: {header['length']})")
            
        # Caso 2: Tabela com Schema (ex: QuestRank)
        else:
            try:
                schema_path = f'schemas/headers/{header["name"]}.json'
                with open(schema_path, "r") as schema_file:
                    schemas = json.load(schema_file)
                    
                    # Seleciona o schema correto (ex: Kuro1)
                    if header["schema"] in schemas:
                         full_schema_obj = schemas[header["schema"]]
                    else:
                         # Fallback se o nome do schema não bater
                         first_key = next(iter(schemas))
                         full_schema_obj = schemas[first_key]
                
                # Separa o conteúdo dos campos
                schema_content = full_schema_obj["schema"]

                # --- CORREÇÃO TARTARUGA V1.2 ---
                # Passamos o objeto COMPLETO (full_schema_obj) para a função get_size,
                # pois ela espera encontrar a chave "schema" dentro dele.
                header["length"] = get_size_from_schema(full_schema_obj)

            except (FileNotFoundError, KeyError, Exception) as e:
                print(f"⚠️ AVISO: Falha ao carregar schema para '{header['name']}' ({e}). Usando modo HEX de emergência.")
                # Se falhar, tenta tratar como Hex se houver dados
                if len(all_header_data) > 0 and "data" in all_header_data[0]:
                     header["length"] = len(bytes.fromhex(all_header_data[0]["data"]))
                     schema_content = {"data": "hex"}
                else:
                     # Se falhou o schema E não tem dados hex (porque está decompilado), é erro fatal
                     # Mas vamos tentar ser resilientes: se for lista vazia, passa.
                     if len(all_header_data) == 0:
                         header["length"] = 0
                         schema_content = {"data": "hex"}
                     else:
                         raise Exception(f"Erro fatal em '{header['name']}': Schema falhou e os dados não estão em HEX. Verifique se o arquivo .json da pasta schemas existe.")

        # Salva o schema resolvido (apenas os campos) para uso no passo de escrita
        header["_resolved_schema"] = schema_content

        # --- O PULO DO GATO: Atualiza o Start Offset ---
        header["start"] = current_table_offset
        
        # Avança o offset para a próxima tabela
        table_size = header["length"] * header["count"]
        current_table_offset += table_size

    # O endereço final das tabelas é onde começa o Heap de Textos
    extra_data_start_addr = current_table_offset
    print(f"🐢 Área de Texto (Heap) vai começar em: 0x{extra_data_start_addr:X}")

    # --- PASSO 2: ESCRITA DO ARQUIVO .TBL ---
    output_filename = f"{filename}.tbl"
    print(f"🐢 Escrevendo {output_filename}...")
    
    with open(output_filename, "w+b") as outputfile:
        # Escreve Magic e Count
        outputfile.write(b"#TBL")
        writeint(outputfile, len(data["headers"]), 4)
        
        # Escreve os Headers (com os offsets corrigidos)
        for header in data["headers"]:
            writetext(outputfile, header["name"], padding=64)
            writeint(outputfile, compute_crc32(header["name"]), 4)
            writeint(outputfile, header["start"], 4)   # <--- Offset Corrigido
            writeint(outputfile, header["length"], 4)
            writeint(outputfile, header["count"], 4)

        # Prepara para escrever os Dados
        extra_data_idx = extra_data_start_addr

        # Loop de escrita das tabelas
        for i, header in enumerate(data["headers"]):
            all_header_data = data["data"][i]["data"]
            schema = header["_resolved_schema"]
            
            # Vai para o início da tabela
            outputfile.seek(header["start"])
            
            for header_data in all_header_data:
                # Se for HEX, escreve direto
                if "data" in schema and schema["data"] == "hex":
                    writehex(outputfile, header_data["data"])
                else:
                    # Se for Schema, usa o packer
                    for key, datatype in schema.items():
                        if key not in header_data:
                             continue
                             
                        key_data = header_data[key]
                        
                        extra_data_idx = pack_data(
                            outputfile, datatype, key_data, extra_data_idx
                        )

        # Se houver dados extras manuais (dump), escreve no final
        if "data_dump" in data:
            outputfile.seek(0, 2)
            writehex(outputfile, data["data_dump"])
            
    print("✅ Reconstrução concluída com sucesso!")

def main() -> None:
    parser = init_argparse()
    args = parser.parse_args()
    if not args.file:
        raise Exception("Preciso de um arquivo JSON para compilar!")
    else:
        pack(args.file)

if __name__ == "__main__":
    main()