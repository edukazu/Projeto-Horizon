import struct
import os
import shutil
import json
import binascii

def patch_padding_v2():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    json_file = "system.py.json"
    
    print(f"🐢 [System Padding Patcher v2] Modo: Full HEX Support")
    
    if not os.path.exists(orig_file): return print(f"❌ {orig_file} não encontrado.")
    if not os.path.exists(json_file): return print(f"❌ {json_file} não encontrado.")

    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    shutil.copyfile(orig_file, mod_file)
    
    with open(mod_file, "r+b") as f:
        content = bytearray(f.read())
        total_updates = 0
        
        for entry in data:
            orig_str = entry.get("original", "")
            new_str = entry.get("translation", "")
            
            if not orig_str or not new_str: continue

            # --- 1. Bytes Originais ---
            if orig_str.startswith("HEX:"):
                orig_bytes = binascii.unhexlify(orig_str[4:].replace(" ", ""))
            else:
                orig_bytes = orig_str.encode("utf-8")

            # --- 2. Bytes da Tradução (CORREÇÃO AQUI) ---
            if new_str.startswith("HEX:"):
                new_bytes = binascii.unhexlify(new_str[4:].replace(" ", ""))
            else:
                new_bytes = new_str.encode("utf-8")
            
            # --- 3. Busca e Substituição ---
            search_start = 0
            count = 0
            
            while True:
                offset = content.find(orig_bytes, search_start)
                if offset == -1: break
                
                # In-Place com Padding de Espaço (0x20)
                if len(new_bytes) <= len(orig_bytes):
                    # Escreve tradução
                    for i in range(len(new_bytes)):
                        content[offset + i] = new_bytes[i]
                    # Preenche sobra com ESPAÇO
                    for i in range(len(new_bytes), len(orig_bytes)):
                        content[offset + i] = 0x20 
                    count += 1
                else:
                    print(f"⚠️ [PULADO] Tradução maior! ({len(new_bytes)} > {len(orig_bytes)})")
                
                search_start = offset + len(orig_bytes)
            
            if count > 0:
                print(f"✅ Atualizado {count} vezes.")
                total_updates += count
            else:
                print(f"❌ Não encontrado: {orig_str[:15]}...")

        f.seek(0)
        f.write(content)
        f.truncate()

    print("-" * 50)
    print(f"🏁 Concluído! Total: {total_updates}")

if __name__ == "__main__":
    patch_padding_v2()