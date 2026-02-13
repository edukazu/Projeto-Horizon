import struct
import os
import shutil

POINTER_MAP = {
    "FreeDungeonData": [12],
    "FreeDungeonMainMenuList": [1, 2, 4, 6],
    "FreeDungeonShopListItemData": [1, 9],
    "FreeDungeonShopTypeList": [3, 4, 5],
    "FreeDungeonMassEffectText": [1, 2],
    "FreeDungeonClearTargetText": [1, 2, 3] # 👇 Atualizado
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

def patch_dungeon_v2():
    orig_file = "t_free_dungeon.tbl"
    mod_file = "t_free_dungeon_MOD.tbl"
    txt_file = "dump_free_dungeon_v2.txt"
    
    print(f"🐢 [Dungeon Patcher v2] Reconstruindo Missões...")
    
    if not os.path.exists(orig_file): return print(f"❌ {orig_file} não encontrado.")
    
    shutil.copyfile(orig_file, mod_file)
    
    if not os.path.exists(txt_file): return print(f"⚠️ {txt_file} não encontrado.")

    # Ler Traduções
    translations = {}
    with open(txt_file, "r", encoding="utf-8") as f:
        for line in f:
            if "|||" in line:
                parts = line.strip().split("|||")
                key = parts[0]
                text = parts[1].replace("\\n", "\n")
                translations[key] = text

    # Aplicar Patch
    with open(mod_file, "r+b") as f:
        f.seek(4)
        count = int.from_bytes(f.read(4), 'little')
        
        headers = {}
        for _ in range(count):
            name = f.read(64).replace(b"\x00", b"").decode("utf-8")
            f.read(4)
            start = readint(f)
            length = readint(f)
            entries = readint(f)
            headers[name] = {"start": start, "length": length, "count": entries}

        updates = 0
        
        for key, new_text in translations.items():
            parts = key.split("|")
            table_name, row, col = parts[0], int(parts[1]), int(parts[2])
            
            if table_name not in headers: continue
            h = headers[table_name]
            
            ptr_offset = h["start"] + (row * h["length"]) + (col * 8)
            
            # Checagem de segurança
            f.seek(ptr_offset)
            current_ptr = struct.unpack("<Q", f.read(8))[0]
            orig_text = read_string_at(f, current_ptr) if current_ptr > 0 else ""
            
            if orig_text == new_text: continue
            
            # Escrever no fim
            f.seek(0, 2)
            pos = f.tell()
            pad = (4 - (pos % 4)) % 4
            if pad > 0: f.write(b'\x00' * pad)
            
            new_ptr_addr = f.tell()
            f.write(new_text.encode("utf-8") + b'\x00')
            
            # Atualizar ponteiro
            f.seek(ptr_offset)
            f.write(struct.pack("<Q", new_ptr_addr))
            
            updates += 1

    print(f"✅ Concluído! {updates} textos atualizados.")
    print(f"📁 Novo arquivo: {mod_file}")

if __name__ == "__main__":
    patch_dungeon_v2()