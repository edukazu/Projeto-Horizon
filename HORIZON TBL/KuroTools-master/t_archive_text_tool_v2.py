import json
import os
import argparse
import struct
import shutil

# Importa o HexManager para usar na reconstrução
try:
    import t_archive_hex_manager_v2
except ImportError:
    print("❌ Erro: t_archive_hex_manager_v2.py não encontrado na pasta.")
    exit()

# Reusamos a lógica do HexManager para ler o binário
STRUCT_MAP = {
    "CharactorContents": {"format": "<QQQ", "fields": ["id", "ptr_name", "ptr_desc"]},
    "GlossaryContents": {"format": "<QQQQQ", "fields": ["id", "ptr_name", "ptr_desc", "ptr_extra1", "ptr_extra2"]},
    "SeriesContents": {"format": "<QQQQ", "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]},
    "LogContents": {"format": "<QQQQ", "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]},
    "PreStoryMainContents": {"format": "<QQQ", "fields": ["id", "ptr_title", "ptr_text"]}
}

def readint(f, size): return int.from_bytes(f.read(size), 'little')

def read_string_from_heap(heap_bytes, rel_offset):
    if rel_offset < 0 or rel_offset >= len(heap_bytes): return ""
    end = heap_bytes.find(b'\x00', rel_offset)
    if end == -1: return heap_bytes[rel_offset:].decode("utf-8", errors="ignore")
    return heap_bytes[rel_offset:end].decode("utf-8", errors="ignore")

def export_txt(tbl_file):
    print(f"🐢 [TxtTool V2] Exportando textos de: {tbl_file}")
    
    with open(tbl_file, "rb") as f:
        f.read(4) # Magic
        header_count = readint(f, 4)
        headers = []
        max_data_end = 0
        
        for _ in range(header_count):
            name = f.read(64).replace(b"\0", b"").decode("utf-8")
            _ = f.read(4)
            start = readint(f, 4)
            length = readint(f, 4)
            count = readint(f, 4)
            headers.append({"name": name, "start": start, "length": length, "count": count})
            if (start + length * count) > max_data_end: max_data_end = start + length * count

        f.seek(max_data_end)
        heap_bytes = f.read()

        for header in headers:
            if header["name"] in STRUCT_MAP:
                out_txt = f"{tbl_file}_{header['name']}.txt"
                print(f"   -> Gerando {out_txt}...")
                
                f.seek(header["start"])
                schema = STRUCT_MAP[header["name"]]
                
                with open(out_txt, "w", encoding="utf-8") as txt:
                    for _ in range(header["count"]):
                        raw = f.read(header["length"])
                        vals = struct.unpack(schema["format"], raw)
                        entry_id = vals[0]
                        
                        for i, field in enumerate(schema["fields"]):
                            if field.startswith("ptr_"):
                                val_addr = vals[i]
                                if val_addr >= max_data_end:
                                    text = read_string_from_heap(heap_bytes, val_addr - max_data_end)
                                    text_clean = text.replace("\n", "\\n")
                                    txt.write(f"{entry_id}__{field} ||| {text_clean}\n")

def import_txt(tbl_file, txt_files):
    print(f"🐢 [TxtTool V2] Injetando traduções em: {tbl_file}")
    
    translations = {} 
    
    for txt_file in txt_files:
        base = os.path.basename(txt_file)
        table_name = None
        for key in STRUCT_MAP.keys():
            if key in base:
                table_name = key
                break
        
        if not table_name:
            print(f"⚠️ Ignorando {txt_file} (Tabela desconhecida)")
            continue
            
        if table_name not in translations: translations[table_name] = {}
        
        print(f"   -> Lendo: {txt_file}...")
        with open(txt_file, "r", encoding="utf-8") as f:
            for line in f:
                # CORREÇÃO CRÍTICA: Split ANTES do Strip
                parts = line.split(" ||| ", 1)
                
                if len(parts) < 2:
                    continue # Linha inválida ou vazia
                
                key = parts[0].strip()
                val = parts[1].strip() # Remove apenas o \n final e espaços extras
                
                # Desnormaliza
                val = val.replace("\\n", "\n")
                translations[table_name][key] = val

    # Gera JSON intermediário usando HexManagerV2
    print("   -> Extraindo estrutura base...")
    t_archive_hex_manager_v2.extract(tbl_file)
    
    json_base = tbl_file + ".json"
    with open(json_base, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    print("   -> Injetando textos no JSON...")
    count = 0
    for block in data["data"]:
        t_name = block["name"]
        if t_name in translations and block["type"] == "struct":
            for entry in block["entries"]:
                eid = entry.get("id")
                
                # Itera sobre as chaves de tradução deste ID
                # Ex: translations["CharactorContents"]["613__ptr_name"]
                
                # Para otimizar, varremos os campos da entrada
                for field in entry.keys():
                    if field.endswith("_text"):
                        base_field = field.replace("_text", "") # ptr_name
                        key_lookup = f"{eid}__{base_field}"
                        
                        if key_lookup in translations[t_name]:
                            entry[field] = translations[t_name][key_lookup]
                            count += 1
                            
    json_ready = "t_archive_TXT_INJECTED.json"
    with open(json_ready, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"   -> {count} textos prontos para inserção.")
    
    print("   -> Gerando TBL final...")
    
    # Prepara o Heap Original para o HexManager achar
    heap_orig = tbl_file + ".heap"
    if not os.path.exists(heap_orig):
         # Tenta achar sem .tbl
         heap_orig = tbl_file.replace(".tbl", "") + ".heap"

    if os.path.exists(heap_orig):
        shutil.copy(heap_orig, "t_archive_TXT_INJECTED.tbl.heap")
    else:
        print(f"⚠️ Aviso: Heap original não encontrado ({heap_orig}). A inserção pode falhar.")

    t_archive_hex_manager_v2.insert(json_ready)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["export", "import"])
    parser.add_argument("tbl_file")
    parser.add_argument("txt_files", nargs="*", help="Arquivos .txt para importar")
    args = parser.parse_args()
    
    if args.mode == "export":
        export_txt(args.tbl_file)
    else:
        import_txt(args.tbl_file, args.txt_files)

if __name__ == "__main__":
    main()