import json
import os
import struct
import argparse
import hashlib

# --- CONFIGURAÇÃO UNIVERSAL V10 (CRC RESTORATION) ---
STRUCT_MAP = {
    # --- t_eventbox.tbl ---
    "EventBoxTableData": {
        "format": "<QQQQQQQ",
        "fields": ["ptr_script_name", "ptr_event_name", "ptr_text_aux", "ptr_condition", "val_flag1", "ptr_flag2", "val_type"]
    },
    
    # --- t_quest.tbl ---
    "QuestRank": {
        "format": "<QQQ", 
        "fields": ["val_id", "ptr_rank_char", "val_unk"]
    },
    "QuestChapterRank": {
        "format": "<IIIII", 
        "fields": ["val_col0", "val_col1", "val_col2", "val_col3", "val_col4"]
    },
    "QuestTitle": {
        "format": "<QQQQQQQQQQ", 
        "fields": ["val_id_hash", "ptr_title", "ptr_client", "val_unk1", "ptr_script", "ptr_empty", "val_flags", "val_2", "val_3", "val_4"]
    },
    "QuestText": {
        "format": "<QQQQQQQ", 
        "fields": ["val_id", "ptr_desc", "ptr_obj_main", "val_unk1", "ptr_obj_short", "val_unk2", "val_unk3"]
    },
    "QuestSubText": {
        "format": "<QQQQQQ", 
        "fields": ["ptr_text1", "ptr_text2", "val_1", "val_2", "val_3", "val_4"]
    },
    "QuestReportMessage": {
        "format": "<QQ", 
        "fields": ["val_id", "ptr_msg"]
    },
    "QuestCheckMessage": {
        "format": "<QQ", 
        "fields": ["val_id", "ptr_msg"]
    },
    "RecruitmentMember": {
        "format": "<QQQQQQQ", 
        "fields": ["val_1", "ptr_name", "ptr_desc", "val_2", "val_3", "val_4", "val_5"]
    },
    "QuestReportBackTexture": {
        "format": "<QQQ", 
        "fields": ["val_id", "ptr_tex1", "ptr_tex2"]
    },
    "StampCharaList": {
        "format": "<QQ", 
        "fields": ["val_id", "val_unk"]
    },
    
    # --- t_lookpoint.json ---
    "LookPointTableData": {
         "format": "<QQQQQ",
         "fields": ["text1", "text2", "text3", "long1", "long2", "long3", "long4", "long5"]
    }
}

def read_string_at(f, offset):
    if offset == 0: return ""
    try:
        pos = f.tell()
        f.seek(offset)
        chars = b""
        while True:
            c = f.read(1)
            if c == b'\x00' or c == b'': break
            chars += c
        f.seek(pos)
        return chars.decode("utf-8", errors="ignore")
    except:
        return ""

def calculate_md5(fname):
    hash_md5 = hashlib.md5()
    with open(fname, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

# --- EXTRAÇÃO (TBL -> JSON) ---
def extract_tbl(filename):
    print(f"🐢 [Manager v10] Extraindo: {filename}")
    
    with open(filename, "rb") as f:
        if f.read(4) != b"#TBL":
            return print("❌ Erro: Assinatura #TBL inválida.")
        
        header_count = struct.unpack("<I", f.read(4))[0]
        headers = []
        
        for _ in range(header_count):
            name = f.read(64).replace(b"\x00", b"").decode("utf-8")
            crc = struct.unpack("<I", f.read(4))[0]
            start, length, count = struct.unpack("<III", f.read(12))
            headers.append({"name": name, "crc": crc, "start": start, "length": length, "count": count})
            
        max_data_end = 0
        for h in headers:
            end = h["start"] + (h["length"] * h["count"])
            if end > max_data_end:
                max_data_end = end
                
        file_size = os.path.getsize(filename)
        output_data = {"headers": headers, "data": []}

        for h in headers:
            block = {"name": h["name"], "data": []}
            if h["count"] == 0:
                output_data["data"].append(block)
                continue

            schema = STRUCT_MAP.get(h["name"])
            f.seek(h["start"])
            for _ in range(h["count"]):
                raw = f.read(h["length"])
                entry = {}
                
                if schema:
                    try:
                        vals = struct.unpack(schema["format"], raw)
                        for i, field_name in enumerate(schema["fields"]):
                            val = vals[i]
                            if field_name.startswith("ptr_") or field_name.startswith("text"):
                                if val == 0:
                                    entry[field_name] = ""
                                elif val >= max_data_end and val < file_size:
                                    entry[field_name] = read_string_at(f, val)
                                else:
                                    entry[field_name] = "" 
                            else:
                                entry[field_name] = val
                    except:
                        entry["hex"] = raw.hex().upper()
                else:
                    entry["hex"] = raw.hex().upper()
                
                block["data"].append(entry)
            
            output_data["data"].append(block)

    json_name = filename.replace(".tbl", ".json")
    with open(json_name, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent="\t")
    print(f"✅ JSON Criado: {json_name}")

# --- INSERÇÃO (CLONE MODE + CRC FIX) ---
def insert_tbl(json_filename, original_tbl_filename):
    print(f"🐢 [Manager v10] Reconstruindo com CLONAGEM ESTRUTURAL + CRC FIX...")
    print(f"   JSON Fonte: {json_filename}")
    print(f"   TBL Original (Molde): {original_tbl_filename}")
    
    if not os.path.exists(original_tbl_filename):
        print("❌ Erro: Preciso do arquivo .tbl original para clonar a estrutura e CRCs.")
        return

    with open(json_filename, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    out_name = json_filename.replace(".json", "_NEW.tbl")
    
    # Abrir Original para leitura paralela
    f_orig = open(original_tbl_filename, "rb")
    
    # 1. Ler Headers do Original para capturar CRCs e navegar
    f_orig.seek(4)
    orig_count = struct.unpack("<I", f_orig.read(4))[0]
    orig_headers = []
    for _ in range(orig_count):
        name = f_orig.read(64).replace(b"\x00", b"").decode("utf-8")
        crc = struct.unpack("<I", f_orig.read(4))[0] # CAPTURA CRC
        start, length, count = struct.unpack("<III", f_orig.read(12))
        orig_headers.append({"name": name, "crc": crc, "start": start, "length": length, "count": count})

    # Calcular offsets do novo arquivo
    num_tables = len(data["headers"])
    header_section_size = 8 + (num_tables * 80)
    current_data_offset = header_section_size
    
    for h_info in data["headers"]:
        h_info["start"] = current_data_offset
        table_size = h_info["length"] * h_info["count"]
        current_data_offset += table_size
        
    heap_start_addr = current_data_offset
    print(f"   -> Heap Seguro começará em: 0x{heap_start_addr:X}")
    
    new_heap = bytearray(b'\x00') 
    string_cache = {"": heap_start_addr} 
    
    with open(out_name, "wb") as out:
        out.write(b"#TBL")
        out.write(struct.pack("<I", num_tables))
        
        for i, h in enumerate(data["headers"]):
            name_bytes = h["name"].encode("utf-8")
            out.write(name_bytes.ljust(64, b"\x00"))
            
            # --- CORREÇÃO V10: USAR CRC DO ORIGINAL ---
            # Se tivermos o CRC no JSON (da extração V10), usamos ele.
            # Se não, usamos o da lista orig_headers (que acabamos de ler).
            if "crc" in h:
                out.write(struct.pack("<I", h["crc"]))
            elif i < len(orig_headers):
                out.write(struct.pack("<I", orig_headers[i]["crc"]))
            else:
                out.write(b"\x00\x00\x00\x00") # Fallback
                
            out.write(struct.pack("<III", h["start"], h["length"], h["count"]))
            
        for h_idx, h in enumerate(data["headers"]):
            block = next((b for b in data["data"] if b["name"] == h["name"]), None)
            
            # Pegar header correspondente no original
            orig_h = orig_headers[h_idx]
            f_orig.seek(orig_h["start"])
            
            if not block:
                out.write(b"\x00" * (h["length"] * h["count"]))
                continue
                
            schema = STRUCT_MAP.get(h["name"])
            
            for entry_idx, entry in enumerate(block["data"]):
                # Ler a linha ORIGINAL para ver os NULLs
                raw_orig = f_orig.read(h["length"])
                
                if "hex" in entry:
                    out.write(bytes.fromhex(entry["hex"]))
                elif schema:
                    orig_vals = struct.unpack(schema["format"], raw_orig)
                    
                    vals = []
                    for field_idx, field in enumerate(schema["fields"]):
                        val = entry.get(field, 0)
                        
                        if isinstance(val, str): 
                            # Lógica de Clone: O Original Manda
                            orig_val = orig_vals[field_idx]
                            
                            if orig_val == 0:
                                vals.append(0)
                            else:
                                if val in string_cache:
                                    vals.append(string_cache[val])
                                else:
                                    str_bytes = val.encode("utf-8") + b"\x00"
                                    current_heap_offset = len(new_heap)
                                    abs_addr = heap_start_addr + current_heap_offset
                                    new_heap.extend(str_bytes)
                                    string_cache[val] = abs_addr
                                    vals.append(abs_addr)
                        else:
                            vals.append(int(val))
                    
                    try:
                        out.write(struct.pack(schema["format"], *vals))
                    except Exception as e:
                        print(f"❌ Erro ao gravar {h['name']}: {e}")
                        return
                        
        out.write(new_heap)
    
    f_orig.close()
    print(f"✅ Arquivo TBL Criado (Estrutura + CRC Clonados): {out_name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["extract", "insert"])
    parser.add_argument("file")
    parser.add_argument("--orig", help="Arquivo .tbl original (obrigatório para insert)", default="t_quest_original.tbl")
    args = parser.parse_args()

    if args.mode == "extract":
        extract_tbl(args.file)
    elif args.mode == "insert":
        insert_tbl(args.file, args.orig)