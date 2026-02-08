import json
import os

def fix_json_swap(filename):
    print(f"🔧 [Fixer] Analisando: {filename}")
    
    if not os.path.exists(filename):
        print("❌ Arquivo não encontrado.")
        return

    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    fixed_count = 0
    
    # Varre todos os blocos de dados
    # O formato do JSON pode variar, então vamos varrer tudo que parecer uma lista de entradas
    blocks = data.get("data", [])
    
    for i, block in enumerate(blocks):
        # Tenta pegar a lista de entradas dentro do bloco
        entries = []
        if isinstance(block, list):
            entries = block
        elif isinstance(block, dict):
            entries = block.get("data", []) or block.get("entries", [])
            
        # Processa cada entrada
        for entry in entries:
            if not isinstance(entry, dict): continue
            
            # --- CORREÇÃO PARA PERSONAGENS E GLOSSÁRIO (Name <-> Desc) ---
            if "ptr_name" in entry and "ptr_desc" in entry:
                val_name = entry["ptr_name"]
                val_desc = entry["ptr_desc"]
                
                # CRITÉRIO DE TROCA:
                # 1. Se o Nome for "T" e a Descrição for longa
                # 2. OU Se o Nome for muito maior que a Descrição (ex: Nome tem 100 letras, Desc tem 5)
                
                should_swap = False
                
                if val_name == "T" and len(val_desc) > 5:
                    should_swap = True
                elif len(val_name) > 50 and len(val_desc) < 20:
                    should_swap = True
                
                if should_swap:
                    entry["ptr_name"] = val_desc
                    entry["ptr_desc"] = val_name
                    fixed_count += 1

            # --- CORREÇÃO PARA LOGS E SÉRIES (Title <-> Text) ---
            # Caso o mesmo erro tenha ocorrido aqui
            if "ptr_title" in entry and "ptr_text" in entry:
                val_title = entry["ptr_title"]
                val_text = entry["ptr_text"]
                
                if len(val_title) > 50 and len(val_text) < 20:
                    entry["ptr_title"] = val_text
                    entry["ptr_text"] = val_title
                    fixed_count += 1

    # Salva o arquivo corrigido
    out_name = "t_archive_TRADUZIDO_FIXED.json"
    with open(out_name, "w", encoding="utf-8") as f:
        json.dump(data, f, indent="\t", ensure_ascii=False)

    print("-" * 40)
    print(f"✅ Correção Concluída!")
    print(f"🔄 Entradas invertidas corrigidas: {fixed_count}")
    print(f"📂 Novo arquivo gerado: {out_name}")

if __name__ == "__main__":
    fix_json_swap("t_archive_TRADUZIDO.json")