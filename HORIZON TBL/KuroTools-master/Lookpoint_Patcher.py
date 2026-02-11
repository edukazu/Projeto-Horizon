import struct
import os
import shutil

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

def patch_lookpoint():
    orig_file = "t_lookpoint.tbl"
    mod_file = "t_lookpoint_MOD.tbl" # Nome diferente para segurança
    txt_file = "dump_lookpoint.txt"
    
    print(f"🐢 [LookPoint Patcher] Iniciando modo Cirúrgico...")
    
    if not os.path.exists(orig_file):
        print(f"❌ {orig_file} não encontrado.")
        return
    
    shutil.copyfile(orig_file, mod_file)
    
    if not os.path.exists(txt_file):
        print(f"⚠️ {txt_file} não encontrado.")
        return

    translations = {}
    with open(txt_file, "r", encoding="utf-8") as f:
        for line in f:
            if "|||" in line:
                key, text = line.split("|||", 1)
                clean_text = text.rstrip('\n').rstrip('\r')
                final_text = clean_text.replace("\\n", "\n")
                translations[key.strip()] = final_text

    with open(mod_file, "r+b") as f:
        f.seek(4)
        count = readint(f)
        headers = {}
        for _ in range(count):
            name = f.read(64).replace(b"\x00", b"").decode("utf-8")
            _ = f.read(4)
            start = readint(f)
            length = readint(f)
            entries = readint(f)
            headers[name] = {"start": start, "length": length, "count": entries}

        f.seek(0, 2)
        pos = f.tell()
        pad = (4 - (pos % 4)) % 4
        if pad > 0: f.write(b'\x00' * pad)
        
        updates = 0
        skips = 0
        
        for key, new_text in translations.items():
            parts = key.split("|")
            if len(parts) != 3: continue
            
            table_name, row, col = parts[0], int(parts[1]), int(parts[2])
            
            if table_name not in headers: continue
            h = headers[table_name]
            
            ptr_offset = h["start"] + (row * h["length"]) + (col * 8)
            f.seek(ptr_offset)
            current_ptr = struct.unpack("<Q", f.read(8))[0]
            
            original_text = ""
            if current_ptr > 0:
                original_text = read_string_at(f, current_ptr)
            
            if original_text == new_text:
                skips += 1
                continue
            
            f.seek(0, 2)
            pos = f.tell()
            pad = (4 - (pos % 4)) % 4
            if pad > 0: f.write(b'\x00' * pad)
            
            new_ptr_addr = f.tell()
            f.write(new_text.encode("utf-8") + b'\x00')
            
            f.seek(ptr_offset)
            f.write(struct.pack("<Q", new_ptr_addr))
            updates += 1

    print(f"✅ Concluído!")
    print(f"   Mantidos: {skips}")
    print(f"   Atualizados: {updates}")
    print(f"   Arquivo Gerado: {mod_file}")

if __name__ == "__main__":
    patch_lookpoint()