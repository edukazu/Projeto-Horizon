import struct
import os
import shutil
import json
import binascii

def patch_fdungeon_smart():
    orig_file = "sys_fdungeon.dat"
    mod_file = "sys_fdungeon_MOD.dat"
    json_file = "sys_fdungeon.py.json" # O arquivo com suas traduções
    
    print(f"🐢 [FDungeon Smart Patcher] Modo: Relink Seguro + Expansão Ilimitada")
    
    if not os.path.exists(orig_file): return print(f"❌ {orig_file} não encontrado.")
    if not os.path.exists(json_file): return print(f"❌ {json_file} não encontrado.")

    # Carregar JSON
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    translations_map = []
    for entry in data:
        orig = entry.get("original", "")
        trans = entry.get("translation", "")
        if orig and trans and orig != trans: # Ignora se não foi traduzido
            translations_map.append((orig, trans))

    if not translations_map:
        return print("⚠️ Nenhuma tradução nova encontrada no JSON.")

    shutil.copyfile(orig_file, mod_file)
    
    with open(mod_file, "r+b") as f:
        content = f.read() # Leitura segura imutável para busca
        
        relinked = 0
        inplace = 0
        
        for orig_str, trans_str in translations_map:
            # Suporte para HEX ou Texto Normal
            if orig_str.startswith("HEX:"):
                orig_bytes = binascii.unhexlify(orig_str[4:].replace(" ", ""))
            else:
                orig_bytes = orig_str.encode("utf-8")
                
            if trans_str.startswith("HEX:"):
                new_bytes = binascii.unhexlify(trans_str[4:].replace(" ", ""))
            else:
                new_bytes = trans_str.encode("utf-8")
            
            # Achar texto original
            text_offset = content.find(orig_bytes)
            if text_offset == -1:
                print(f"❌ [NÃO ENCONTRADO] {orig_str[:20]}...")
                continue
                
            # Procurar o ponteiro que aponta para esse texto
            ptr_bytes = struct.pack("<I", text_offset)
            ptr_idx = content.find(ptr_bytes)
            
            if ptr_idx != -1:
                # TEM PONTEIRO! Vamos jogar pro final e relinkar
                f.seek(0, 2)
                pos = f.tell()
                pad = (4 - (pos % 4)) % 4
                if pad > 0: f.write(b'\x00' * pad)
                
                new_addr = f.tell()
                f.write(new_bytes + b'\x00')
                
                # Atualiza todos os ponteiros
                search_start = 0
                while True:
                    idx = content.find(ptr_bytes, search_start)
                    if idx == -1: break
                    f.seek(idx)
                    f.write(struct.pack("<I", new_addr))
                    search_start = idx + 4
                
                relinked += 1
                print(f"✅ [RELINKADO] {orig_str[:20]}...")

            else:
                # SEM PONTEIRO (Raro, mas acontece em algumas variáveis de sistema)
                # Fazemos In-Place Seguro (truncando se for maior, preenchendo se for menor)
                if len(new_bytes) <= len(orig_bytes):
                    f.seek(text_offset)
                    f.write(new_bytes)
                    padding = len(orig_bytes) - len(new_bytes)
                    if padding > 0: f.write(b'\x00' * padding)
                    inplace += 1
                    print(f"✅ [IN-PLACE] {orig_str[:20]}...")
                else:
                    print(f"⚠️ [TRUNCADO - Sem espaço e sem ponteiro] {orig_str[:20]}...")
                    f.seek(text_offset)
                    f.write(new_bytes[:len(orig_bytes)])
                    inplace += 1

    print("-" * 50)
    print(f"🏁 Cirurgia Concluída!")
    print(f"   Frases Relinkadas (Tamanho Ilimitado): {relinked}")
    print(f"   Frases Substituídas In-Place: {inplace}")
    print(f"   Arquivo Gerado: {mod_file}")

if __name__ == "__main__":
    patch_fdungeon_smart()