import json
import os
import shutil

def smart_patch():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    json_file = "system.py.json" # Vamos usar seu JSON, mas focado nessas strings
    
    print(f"🐢 [System Smart Patcher] Iniciando cirurgia...")
    
    if not os.path.exists(orig_file):
        print(f"❌ {orig_file} não encontrado.")
        return

    # Cria cópia de trabalho
    shutil.copyfile(orig_file, mod_file)
    
    # Carrega as instruções
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            translations = json.load(f)
    except Exception as e:
        print(f"❌ Erro ao ler JSON: {e}")
        return

    with open(mod_file, "r+b") as f:
        data = f.read()
        
        updates = 0
        
        for entry in translations:
            original = entry.get("original")
            translation = entry.get("translation")
            
            if not original or not translation: continue
            
            # Ignora comandos de sistema, foca no texto
            if "system." in original or "VAR_" in original: continue

            b_orig = original.encode("utf-8")
            b_trans = translation.encode("utf-8")
            
            # SEGURANÇA: A tradução não pode ser maior que o original neste método
            if len(b_trans) > len(b_orig):
                print(f"⚠️ [PULADO] Tradução muito longa para '{original}':")
                print(f"   Orig: {len(b_orig)} bytes | Nova: {len(b_trans)} bytes")
                print(f"   Dica: Abrevie para caber.")
                continue

            # Procura todas as ocorrências
            start = 0
            count_replaced = 0
            while True:
                offset = data.find(b_orig, start)
                if offset == -1: break
                
                # Vai até o local
                f.seek(offset)
                # Escreve a tradução
                f.write(b_trans)
                # Se sobrou espaço, preenche com 00 (Null terminator)
                padding = len(b_orig) - len(b_trans)
                if padding > 0:
                    f.write(b'\x00' * padding)
                
                count_replaced += 1
                start = offset + len(b_orig)
            
            if count_replaced > 0:
                print(f"✅ '{original}' -> '{translation}' (Substituído {count_replaced} vezes)")
                updates += 1
            else:
                print(f"❌ '{original}' não encontrado no binário.")

    print(f"\n🏁 Concluído! {updates} termos atualizados em '{mod_file}'.")

if __name__ == "__main__":
    smart_patch()