import json
import os
import struct
import argparse
import hashlib

# --- CONFIGURAÇÃO UNIVERSAL COMPLETA ---
STRUCT_MAP = {
    # --- t_eventbox.tbl (CAIXAS DE EVENTO / GATILHOS) ---
    "EventBoxTableData": {
        "format": "<QQQQQQQ",
        "fields": ["ptr_script_name", "ptr_event_name", "ptr_text_aux", "ptr_condition", "val_flag1", "ptr_flag2", "val_type"]
    },

    # --- t_archive.tbl (PERSONAGENS / DIGEST / TIMELINE) ---
    
    # 1. Tabelas de Conteúdo (Já conhecidas)
    "CharactorContents": {
        "format": "<QQQ", 
        "fields": ["id", "ptr_name", "ptr_desc"]
    },
    "GlossaryContents": {
        "format": "<QQQQQ", 
        "fields": ["id", "ptr_name", "ptr_desc", "ptr_extra1", "ptr_extra2"]
    },
    "SeriesContents": {
        "format": "<QQQQ", 
        "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]
    },
    "LogContents": {
        "format": "<QQQQ", 
        "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]
    },
    "PreStoryMainContents": {
        "format": "<QQQ", 
        "fields": ["id", "ptr_title", "ptr_text"]
    },

    # 2. Tabelas de Listas (NOVAS - Descobertas Agora!)
    "TimeLineList": {
        "format": "<QQQQ",
        "fields": ["id", "ptr_year", "ptr_event_desc", "ptr_extra"]
    },
    "PreStoryList": {
        "format": "<QQQQQQQQ", 
        "fields": ["id", "ptr_title", "ptr_res1", "ptr_res2", "ptr_extra1", "ptr_extra2", "data1", "data2"]
    },
    "SeriesList": {
        "format": "<QQ",
        "fields": ["id", "ptr_name"]
    },
    "LogList": {
        "format": "<QQQQ",
        "fields": ["id", "ptr_chapter_name", "ptr_next_chapter", "data1"]
    },
    "GlossarySelect": {
        "format": "<QQ",
        "fields": ["id", "ptr_category_name"]
    },
    "CharactorSelect": {
        "format": "<QQ",
        "fields": ["id", "ptr_category_name"]
    },
    
    # "GlossaryList" e "CharactorList" parecem ser índices técnicos, 
    # mas se quiser tentar traduzir algo neles, a estrutura provável é:
    # CharactorList (40 bytes) -> <QQQQQ
    # GlossaryList (24 bytes) -> <QQQ

    # --- t_text.tbl (INTERFACE) ---
    "TextTableData": {
        "format": "<QQ", 
        "fields": ["ptr_key", "ptr_text"]
    }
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
    print(f"🐢 [Universal Manager V2] Extraindo: {filename}")
    
    with open(filename, "rb") as f:
        if f.read(4) != b"#TBL": return print("❌ Arquivo inválido.")
        
        header_count = readint(f, 4)
        headers = []
        max_data_end = 0
        
        for _ in range(header_count):
            name = f.read(64).replace(b"\0", b"").decode("utf-8")
            crc = readint(f, 4)
            start = readint(f, 4)
            length = readint(f, 4)
            count = readint(f, 4)
            headers.append({"name": name, "crc": crc, "start": start, "length": length, "count": count})
            if (start + length * count) > max_data_end: max_data_end = start + length * count
            
        f.seek(max_data_end)
        heap_bytes = f.read()
        
        output = {"headers": headers, "data": []}
        
        for header in headers:
            f.seek(header["start"])
            block = {"name": header["name"], "entries": []}
            
            if header["name"] in STRUCT_MAP:
                block["type"] = "struct"
                schema = STRUCT_MAP[header["name"]]
                expected_size = struct.calcsize(schema["format"])
                
                # Verificação de segurança
                if expected_size != header["length"]:
                    print(f"⚠️  Aviso: {header['name']} tem tamanho {header['length']}, mas esquema espera {expected_size}. Pulando para evitar erro.")
                    block["type"] = "hex"
                    for _ in range(header["count"]):
                        block["entries"].append(f.read(header["length"]).hex().upper())
                else:
                    for _ in range(header["count"]):
                        raw = f.read(header["length"])
                        vals = struct.unpack(schema["format"], raw)
                        entry = {}
                        for i, field in enumerate(schema["fields"]):
                            val = vals[i]
                            if field.startswith("ptr_"):
                                entry[field + "_addr"] = val
                                if val >= max_data_end:
                                    entry[field + "_text"] = read_string_from_heap(heap_bytes, val - max_data_end)
                                else:
                                    entry[field + "_text"] = ""
                            else:
                                entry[field] = val
                        block["entries"].append(entry)
            else:
                block["type"] = "hex"
                for _ in range(header["count"]):
                    block["entries"].append(f.read(header["length"]).hex().upper())
            
            output["data"].append(block)

    with open(filename + ".json", "w", encoding="utf-8") as f: json.dump(output, f, indent=2, ensure_ascii=False)
    with open(filename + ".heap", "wb") as f: f.write(heap_bytes)
    print(f"✅ JSON gerado: {filename}.json")

def insert(json_filename):
    print(f"🐢 [Universal Manager V2] Reconstruindo: {json_filename}")
    
    base_name = json_filename.replace(".json", "")
    heap_name = base_name + ".heap"
    if not os.path.exists(heap_name):
         if ".tbl" in base_name: heap_name = base_name.replace(".tbl", "") + ".tbl.heap"
    
    if not os.path.exists(heap_name): return print(f"❌ Erro: Heap não encontrado ({heap_name})")

    with open(json_filename, "r", encoding="utf-8") as f: data = json.load(f)
    with open(heap_name, "rb") as f: original_heap = f.read()

    headers = data["headers"]
    blocks = data["data"]
    
    new_heap = bytearray(original_heap)
    new_string_cache = {} 
    
    heap_start_addr = 0
    for h in headers:
        end = h["start"] + (h["length"] * h["count"])
        if end > heap_start_addr: heap_start_addr = end
    
    out_name = base_name + "_NEW" if not base_name.endswith(".tbl") else base_name.replace(".tbl", "_NEW.tbl")
    
    with open(out_name, "wb") as out:
        out.write(b"#TBL")
        writeint(out, len(headers), 4)
        
        for h in headers:
            out.write(h["name"].encode("utf-8").ljust(64, b'\x00'))
            writeint(out, h["crc"], 4)
            writeint(out, h["start"], 4)
            writeint(out, h["length"], 4)
            writeint(out, h["count"], 4)
            
        for i, block in enumerate(blocks):
            h = headers[i]
            if out.tell() < h["start"]: out.write(b'\x00' * (h["start"] - out.tell()))
            
            if block["type"] == "struct":
                schema = STRUCT_MAP[block["name"]]
                for entry in block["entries"]:
                    vals = []
                    for field in schema["fields"]:
                        if field.startswith("ptr_"):
                            text = entry.get(field + "_text", "")
                            old_addr = entry.get(field + "_addr", 0)
                            
                            old_text_in_heap = ""
                            if old_addr >= heap_start_addr:
                                rel = old_addr - heap_start_addr
                                old_text_in_heap = read_string_from_heap(original_heap, rel)
                            
                            if text == old_text_in_heap:
                                vals.append(old_addr)
                            else:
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
        
        out.write(new_heap)

    print(f"✅ Arquivo Criado: {out_name}")
    
    orig_file = base_name if os.path.exists(base_name) else base_name.replace("_NEW", "")
    if os.path.exists(orig_file):
        print(f"   MD5 Original: {calculate_md5(orig_file)}")
        print(f"   MD5 Novo:     {calculate_md5(out_name)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["extract", "insert"])
    parser.add_argument("file")
    args = parser.parse_args()
    if args.mode == "extract": extract(args.file)
    else: insert(args.file)