import struct
import os

# 🗺️ MAPA DO TESOURO V2 (Com Missões)
POINTER_MAP = {
    "FreeDungeonData": [12],
    "FreeDungeonMainMenuList": [1, 2, 4, 6],
    "FreeDungeonShopListItemData": [1, 9],
    "FreeDungeonShopTypeList": [3, 4, 5],
    "FreeDungeonMassEffectText": [1, 2],
    # 👇 NOVA TABELA DETECTADA (Missões)
    "FreeDungeonClearTargetText": [1, 2, 3] 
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
            if c == b'\x00' or c == b'': break
            s += c
        return s.decode("utf-8", "ignore")
    finally:
        f.seek(pos)

def dump_dungeon_v2():
    filename = "t_free_dungeon.tbl" # Use o original se possível
    output_txt = "dump_free_dungeon_v2.txt"
    
    print(f"🐢 [Dungeon Dumper v2] Explorando missões em: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado.")
        return

    extracted_lines = []
    
    with open(filename, "rb") as f:
        f.read(4) 
        count = int.from_bytes(f.read(4), 'little')
        
        headers = []
        for _ in range(count):
            name = f.read(64).replace(b"\x00", b"").decode("utf-8")
            f.read(4)
            start = readint(f)
            length = readint(f)
            entries = readint(f)
            headers.append({"name": name, "start": start, "length": length, "count": entries})

        for h in headers:
            if h["name"] not in POINTER_MAP: continue
            
            ptr_indices = POINTER_MAP[h["name"]]
            print(f"   ⛏️  Minerando: {h['name']} ({h['count']} entradas)")
            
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
                            if text:
                                clean_text = text.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")
                                line = f"{h['name']}|{row}|{col}|||{clean_text}"
                                extracted_lines.append(line)

    with open(output_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(extracted_lines))
        
    print(f"✅ Extração V2 concluída! Arquivo: {output_txt}")

if __name__ == "__main__":
    dump_dungeon_v2()