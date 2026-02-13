import struct
import os
import shutil
import json
import binascii

def patch_system_smart_v2():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    json_file = "system.py.json"
    
    print(f"🐢 [System Smart Patcher v2] Modo: Relink Seguro + HEX Support")
    
    if not os.path.exists(orig_file): return print(f"❌ {orig_file} não encontrado.")
    if not os.path.exists(json_file): return print(f"❌ {json_file} não encontrado.")

    # Carregar JSON
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # Preparar Mapa
    translations_map = []
    for entry in data:
        orig = entry.get("original", "")
        trans = entry.get("translation", "")
        if orig and trans:
            translations_map.append((orig, trans))

    shutil.copyfile(orig_file, mod_file)
    
    with open(mod_file, "r+b") as f:
        content = f.read() # Leitura segura imutável para busca
        f.seek(0, 2)       # Prepara para escrever no fim
        
        # Alinhamento inicial
        pos = f.tell()
        pad = (4 - (pos % 4)) % 4
        if pad > 0: f.write(b'\x00' * pad)

        relinked = 0
        inplace = 0
        errors = 0
        
        for orig_str, new_str in translations_map:
            # --- 1. PREPARAR BYTES ORIGINAIS (TEXTO ou HEX) ---
            if orig_str.startswith("HEX:"):
                # Limpa espaços e converte hex para bytes
                clean_hex = orig_str[4:].replace(" ", "")
                orig_bytes = binascii.unhexlify(clean_hex)
                debug_name = f"HEX[{clean_hex[:6]}...]"
            else:
                orig_bytes = orig_str.encode("utf-8")
                debug_name = orig_str[:20]

            new_bytes = new_str.encode("utf-8")
            
            # --- 2. BUSCAR NO ARQUIVO ---
            # Tenta achar exato (com null terminator se possível)
            text_offset = content.find(orig_bytes + b'\x00')
            if text_offset == -1:
                text_offset = content.find(orig_bytes)
            
            if text_offset == -1:
                print(f"❌ Não encontrado: '{debug_name}'")
                errors += 1
                continue

            # --- 3. VERIFICAR PONTEIROS (Estratégia Relink) ---
            ptr_bytes = struct.pack("<I", text_offset)
            ptr_location = content.find(ptr_bytes)
            
            if ptr_location != -1:
                # TEM PONTEIRO! Vamos fazer Relink (Seguro para textos maiores)
                # Escreve tradução no fim do arquivo
                f.seek(0, 2)
                pos = f.tell()
                pad = (4 - (pos % 4)) % 4
                if pad > 0: f.write(b'\x00' * pad)
                
                new_addr = f.tell()
                f.write(new_bytes + b'\x00')
                
                # Atualiza TODOS os ponteiros que apontavam para o antigo
                search_start = 0
                while True:
                    idx = content.find(ptr_bytes, search_start)
                    if idx == -1: break
                    f.seek(idx)
                    f.write(struct.pack("<I", new_addr))
                    search_start = idx + 4
                
                relinked += 1
                # print(f"✅ RELINK: {debug_name}")

            else:
                # SEM PONTEIRO! Vamos fazer In-Place (Sobrescrever)
                # Só funciona se o novo for menor ou igual
                if len(new_bytes) <= len(orig_bytes):
                    f.seek(text_offset)
                    f.write(new_bytes)
                    # Preenche sobra com 00
                    padding = len(orig_bytes) - len(new_bytes)
                    if padding > 0: f.write(b'\x00' * padding)
                    
                    inplace += 1
                    # print(f"✅ IN-PLACE: {debug_name}")
                else:
                    print(f"⚠️ TRUNCADO (Sem espaço): {debug_name}")
                    print(f"   Orig: {len(orig_bytes)} bytes | Novo: {len(new_bytes)} bytes")
                    # Corta para caber
                    f.seek(text_offset)
                    f.write(new_bytes[:len(orig_bytes)])
                    inplace += 1

    print("-" * 50)
    print(f"🏁 Concluído!")
    print(f"   Relinkados (Expandidos): {relinked}")
    print(f"   In-Place (Mesmo tamanho): {inplace}")
    print(f"   Erros: {errors}")
    print(f"📁 Arquivo Gerado: {mod_file}")

if __name__ == "__main__":
    patch_system_smart_v2()