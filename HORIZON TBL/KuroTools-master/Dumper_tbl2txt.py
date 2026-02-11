import struct
import os

POINTER_MAP = {
    "QuestRank": [1],
    "QuestTitle": [1, 2, 4, 5], 
    "QuestText": [1, 2, 4],     
    "QuestSubText": [0, 1],
    "QuestReportMessage": [1],
    "QuestCheckMessage": [1],
    "RecruitmentMember": [1, 2],
    "QuestReportBackTexture": [1, 2],
}

def readint(f): return int.from_bytes(f.read(4), 'little')

def read_string_at(f, offset):
    if offset == 0: return ""
    pos = f.tell()
    try:
        f.seek(offset)
        s = b""
        while True:
            c = f.read(1)
            # A ÚNICA coisa que para a leitura é o byte 0x00
            if c == b'\x00' or c == b'': break
            s += c
        return s.decode("utf-8", "ignore")
    finally:
        f.seek(pos)

def dump_text_robust():
    filename = "t_quest_original.tbl"
    output_txt = "dump_quest_fixed.txt"
    
    print(f"🐢 [Binary Dumper v2] Extração Robusta de: {filename}")
    
    if not os.path.exists(filename):
        print("❌ Arquivo t_quest_original.tbl não encontrado.")
        return

    extracted_lines = []
    
    with open(filename, "rb") as f:
        f.read(4) 
        count = readint(f)
        headers = []
        for _ in range(count):
            name = f.read(64).replace(b"\x00", b"").decode("utf-8")
            _ = f.read(4) 
            start = readint(f)
            length = readint(f)
            entries = readint(f)
            headers.append({"name": name, "start": start, "length": length, "count": entries})

        for h in headers:
            if h["name"] not in POINTER_MAP: continue
            if h["count"] == 0: continue
            
            ptr_indices = POINTER_MAP[h["name"]]
            
            print(f"   Processando {h['name']}...")
            f.seek(h["start"])
            
            for row in range(h["count"]):
                raw_row = f.read(h["length"])
                num_qwords = h["length"] // 8
                vals = struct.unpack(f"<{num_qwords}Q", raw_row)
                
                for col in ptr_indices:
                    if col < len(vals):
                        ptr = vals[col]
                        if ptr > 0:
                            text = read_string_at(f, ptr)
                            
                            # CRÍTICO: Substituir quebras de linha por tag segura
                            # para que o texto fique em UMA linha no TXT final
                            clean_text = text.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")
                            
                            line = f"{h['name']}|{row}|{col}|||{clean_text}"
                            extracted_lines.append(line)

    with open(output_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(extracted_lines))
        
    print(f"✅ Dump concluído: {output_txt}")
    print("   Verifique se os textos longos agora estão completos (em uma linha só).")

if __name__ == "__main__":
    dump_text_robust()