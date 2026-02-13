import struct
import os
import shutil

# MESMA CONFIGURAÇÃO DO DUMPER
POINTER_MAP = {
    "FishInfo": [20]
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

def patch_fishing():
    orig_file = "t_minigame_fishing.tbl"
    mod_file = "t_minigame_fishing_MOD.tbl"
    txt_file = "dump_fishing.txt"
    
    print(f"🐢 [Fishing Patcher] Iniciando reintrodução dos peixes...")
    
    if not os.path.exists(orig_file): return print(f"❌ {orig_file} não encontrado.")
    
    # Copia original para modificar
    shutil.copyfile(orig_file, mod_file)
    
    if not os.path.exists(txt_file): return print(f"⚠️ {txt_file} não encontrado.")

    # 1. Carregar Traduções
    translations = {}
    with open(txt_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or "|||" not in line: continue
            parts = line.split("|||")
            key = parts[0] # Tabela|Row|Col
            text = parts[1]
            # Restaura quebras de linha
            final_text = text.replace("\\n", "\n")
            translations[key] = final_text

    # 2. Ler Estrutura e Aplicar Patch
    with open(mod_file, "r+b") as f:
        # Ler Header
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

        # Aplicar alterações
        updates = 0
        skips = 0
        
        # Prepara cursor no final do arquivo para escrever textos novos
        f.seek(0, 2)
        
        for key, new_text in translations.items():
            parts = key.split("|")
            table_name, row, col = parts[0], int(parts[1]), int(parts[2])
            
            if table_name not in headers: continue
            h = headers[table_name]
            
            # Localizar onde está o ponteiro antigo
            ptr_offset = h["start"] + (row * h["length"]) + (col * 8)
            
            # Ler texto original para comparar (evitar inchaço desnecessário)
            f.seek(ptr_offset)
            current_ptr = struct.unpack("<Q", f.read(8))[0]
            orig_text = read_string_at(f, current_ptr) if current_ptr > 0 else ""
            
            if orig_text == new_text:
                skips += 1
                continue
            
            # Escrever novo texto no FIM do arquivo
            f.seek(0, 2)
            pos = f.tell()
            # Alinhamento 4 bytes (opcional mas bom)
            pad = (4 - (pos % 4)) % 4
            if pad > 0: f.write(b'\x00' * pad)
            
            new_ptr_addr = f.tell()
            f.write(new_text.encode("utf-8") + b'\x00')
            
            # Atualizar o ponteiro na tabela
            f.seek(ptr_offset)
            f.write(struct.pack("<Q", new_ptr_addr))
            
            updates += 1

    print("-" * 50)
    print(f"✅ Concluído!")
    print(f"   Atualizados: {updates}")
    print(f"   Ignorados (Sem mudança): {skips}")
    print(f"   Arquivo Gerado: {mod_file}")

if __name__ == "__main__":
    patch_fishing()