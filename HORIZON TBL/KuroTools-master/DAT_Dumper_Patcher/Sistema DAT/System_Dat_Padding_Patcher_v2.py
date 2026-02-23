import json
import os
import shutil

def hex_to_bytes(hex_str):
    hex_str = hex_str.replace("HEX: ", "").replace(" ", "").strip()
    return bytes.fromhex(hex_str)

def apply_padding_patch():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    json_file = "system_padding.json" # Lendo o novo JSON
    
    print(f"🐢 [Padding Patcher] Iniciando cirurgia visual em: {orig_file}")
    
    if not os.path.exists(orig_file): return print(f"❌ {orig_file} não encontrado.")
    
    shutil.copyfile(orig_file, mod_file)
    
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            translations = json.load(f)
    except Exception as e:
        return print(f"❌ Erro ao ler JSON: {e}")

    with open(mod_file, "r+b") as f:
        data = f.read()
        updates = 0
        
        for entry in translations:
            original = entry.get("original")
            translation = entry.get("translation")
            
            if not original.startswith("HEX:") or not translation.startswith("HEX:"):
                continue
                
            b_orig = hex_to_bytes(original)
            b_trans = hex_to_bytes(translation)

            start = 0
            count_replaced = 0
            while True:
                offset = data.find(b_orig, start)
                if offset == -1: break
                
                # Executa a cirurgia no offset exato
                f.seek(offset)
                f.write(b_trans)
                
                # O Pulo do Gato: Preenche a "gordura" (bytes que sobraram) com espaços invisíveis (0x20)
                # O Nível 2 original tem 62 bytes. A versão limpa tem 42 bytes. 
                # Vamos injetar 20 espaços na frente para que o arquivo continue exatamente do mesmo tamanho.
                padding = len(b_orig) - len(b_trans)
                if padding > 0:
                    f.write(b'\x20' * padding) 
                
                count_replaced += 1
                start = offset + len(b_orig)
            
            if count_replaced > 0:
                print(f"✅ Substituída sujeira (Offset HEX) {count_replaced} vezes")
                updates += 1
            else:
                print(f"❌ Não encontrado no binário. Verifique o HEX.")

    print(f"\n🏁 Concluído! {updates} blocos corrigidos em '{mod_file}'.")

if __name__ == "__main__":
    apply_padding_patch()