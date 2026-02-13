import struct
import os
import shutil
import json

def patch_system_smart():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    json_file = "system.py.json"
    
    print(f"🐢 [System Smart Patcher] Iniciando modo Híbrido (Relink + In-Place)...")
    
    if not os.path.exists(orig_file):
        print(f"❌ {orig_file} não encontrado.")
        return
    
    if not os.path.exists(json_file):
        print(f"❌ {json_file} não encontrado.")
        return

    # 1. Carregar JSON e criar Mapa de Tradução
    print("   Carregando JSON...")
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    translations_map = {}
    for entry in data:
        orig = entry.get("original", "")
        trans = entry.get("translation", "")
        # Remove tags como <C1> para busca se necessário, mas idealmente mantemos
        if orig and trans and orig != trans:
            translations_map[orig] = trans

    print(f"   -> {len(translations_map)} frases para processar.")

    shutil.copyfile(orig_file, mod_file)
    
    with open(mod_file, "r+b") as f:
        content = f.read()
        
        # Preparar para Append (Estratégia A)
        f.seek(0, 2)
        pos = f.tell()
        pad = (4 - (pos % 4)) % 4
        if pad > 0: f.write(b'\x00' * pad)
        
        relinked_count = 0
        inplace_count = 0
        errors = 0
        truncated_count = 0
        
        for orig_text, new_text in translations_map.items():
            orig_bytes = orig_text.encode("utf-8")
            new_bytes = new_text.encode("utf-8")
            
            # Buscar texto original
            # Tenta com null terminator primeiro
            text_offset = content.find(orig_bytes + b'\x00')
            if text_offset == -1:
                text_offset = content.find(orig_bytes)
            
            if text_offset == -1:
                # print(f"⚠️ Texto não encontrado no arquivo: '{orig_text[:20]}...'")
                errors += 1
                continue

            # Buscar Ponteiro
            ptr_bytes = struct.pack("<I", text_offset)
            ptr_location = content.find(ptr_bytes)
            
            # --- ESTRATÉGIA A: RELINK (Se tiver ponteiro) ---
            if ptr_location != -1:
                # Escreve no fim
                f.seek(0, 2)
                pos = f.tell()
                pad = (4 - (pos % 4)) % 4
                if pad > 0: f.write(b'\x00' * pad)
                
                new_addr = f.tell()
                f.write(new_bytes + b'\x00')
                
                # Atualiza ponteiros
                search_start = 0
                while True:
                    idx = content.find(ptr_bytes, search_start)
                    if idx == -1: break
                    f.seek(idx)
                    f.write(struct.pack("<I", new_addr))
                    search_start = idx + 4
                
                relinked_count += 1
                
            # --- ESTRATÉGIA B: IN-PLACE (Se NÃO tiver ponteiro) ---
            else:
                # print(f"   ℹ️ Sem ponteiro para: '{orig_text[:20]}...'. Tentando In-Place.")
                
                # Checa tamanho
                len_orig = len(orig_bytes)
                len_new = len(new_bytes)
                
                if len_new <= len_orig:
                    # Cabe! Sobrescreve e preenche com 00
                    f.seek(text_offset)
                    f.write(new_bytes)
                    padding = len_orig - len_new
                    if padding > 0:
                        f.write(b'\x00' * padding)
                    inplace_count += 1
                else:
                    # Não cabe! Corta o texto novo
                    print(f"⚠️ [TRUNCADO] '{new_text[:20]}...' é maior que o espaço original.")
                    f.seek(text_offset)
                    f.write(new_bytes[:len_orig]) # Escreve só o que cabe
                    truncated_count += 1
                    inplace_count += 1

    print("-" * 50)
    print(f"✅ Concluído!")
    print(f"   Relinkados (Seguro):      {relinked_count}")
    print(f"   In-Place (Sobrescritos):  {inplace_count}")
    print(f"   Truncados (Cortados):     {truncated_count}")
    print(f"   Não encontrados:          {errors}")
    print(f"   Arquivo Gerado: {mod_file}")

if __name__ == "__main__":
    patch_system_smart()