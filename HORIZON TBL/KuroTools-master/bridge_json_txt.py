import json
import os

# --- CONFIGURAÇÃO UNIVERSAL ---
SEPARADOR = " ||| " 

# O "Cérebro" do Script: Mapeamento Total (V12)
MAPA_CAMPOS = {
    # --- SIMPLES (Um campo por linha) ---
    "QSChapter": "chapter",       # t_main, t_book, t_notehelp, t_notemons
    "QSText": "text",             # t_main, t_quest
    "TextTableData": "text",      # t_text
    "NaviTextData": "text",       # t_navi
    "PlaceTableData": "name",     # t_place
    "QSBook": "title",            # t_book
    "QSHelp": "text",             # t_notehelp
    "MasterQuartzMemo": "text",   # t_mstqrt
    
    # Ranks de Missão (t_quest) - NOVO DA V12!
    "QSRank": "text",

    # --- COMPOSTOS (Múltiplos campos por linha) ---
    
    # Títulos de Missão (t_quest e t_main) - ATUALIZADO V12!
    # Agora pega o Título E as Pessoas envolvidas (Cliente/Alvo)
    "QSTitle": ["title", "persons"],

    # Monstros (t_mons)
    "status": ["name", "description"],
    
    # Magias, Crafts e S-Crafts (t_magic)
    "magic": ["name", "description"],

    # Itens (t_item)
    "item": ["name", "description"],
    
    # DLCs e Bônus
    "dlc": ["name", "description"],           
    "hkitugi_lst": ["text", "description"],
    
    # Habilidades de Link
    "LinkAbList": ["name", "description"],
    
    # Culinária (O Chefão)
    "QSCook": [
        "regular_name", 
        "superb description_1", "superb description_2",
        "regular description_1", "regular description_2",
        "peculiar description_1", "peculiar description_2",
        "unique description_1", "unique description_2"
    ]
}

def listar_jsons():
    arquivos = [f for f in os.listdir('.') if f.endswith('.json')]
    if not arquivos: return []
    return arquivos

def selecionar_arquivo():
    arquivos = listar_jsons()
    if not arquivos:
        print("❌ Nenhum arquivo .json encontrado.")
        return None

    print("\n📂 Arquivos Encontrados:")
    for i, arq in enumerate(arquivos):
        print(f"   {i+1}. {arq}")
    
    while True:
        try:
            escolha_str = input("\n👉 Escolha o número do arquivo: ")
            if not escolha_str.isdigit(): continue
            escolha = int(escolha_str)
            if 1 <= escolha <= len(arquivos):
                return arquivos[escolha-1]
        except ValueError: pass

def json_to_txt(arquivo_json):
    nome_txt = arquivo_json.replace('.json', '_translate.txt')
    print(f"\n🐢 [Exportando] {arquivo_json} -> {nome_txt}...")
    
    try:
        with open(arquivo_json, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"❌ Erro ao ler JSON: {e}")
        return

    entries = data.get("entries", [])
    lines_to_write = []
    seq_count = 0 
    
    for i, entry in enumerate(entries):
        header = entry.get("header")
        values = entry.get("values", {})
        
        config_campos = MAPA_CAMPOS.get(header)
        
        if config_campos:
            # Garante lista
            campos_para_ler = config_campos if isinstance(config_campos, list) else [config_campos]
            
            for campo in campos_para_ler:
                if campo in values:
                    texto_original = values[campo]
                    texto_safe = str(texto_original).replace("\n", "\\n").replace("\r", "")
                    
                    # Filtro de Limpeza
                    if texto_safe == "0" and header == "QSCook":
                        continue
                    
                    # Filtro de Limpeza para Quests (Ignora ??? vazios ou placeholders inúteis)
                    if campo == "persons" and (texto_safe == "" or texto_safe == "0"):
                        continue

                    # ID Composto
                    if isinstance(config_campos, list):
                        id_final = f"{i}__{campo}"
                    else:
                        id_final = f"{i}"
                        
                    line = f"{id_final}{SEPARADOR}{texto_safe}\n"
                    lines_to_write.append(line)
                    seq_count += 1

    with open(nome_txt, "w", encoding="utf-8") as f:
        f.writelines(lines_to_write)
    
    print(f"✅ Sucesso! {seq_count} linhas extraídas.")
    print(f"   📄 Arquivo gerado: {nome_txt}")

def txt_to_json(arquivo_json):
    nome_txt = arquivo_json.replace('.json', '_translate.txt')
    print(f"\n🐢 [Importando] {nome_txt} -> {arquivo_json}...")
    
    if not os.path.exists(nome_txt):
        print(f"❌ Erro: '{nome_txt}' não existe.")
        return

    with open(arquivo_json, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    entries = data.get("entries", [])
    updates = 0
    
    with open(nome_txt, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            
            if SEPARADOR in line:
                parts = line.split(SEPARADOR, 1)
                id_str = parts[0].strip()
                new_text = parts[1].strip()
                
                try:
                    idx = -1
                    campo_alvo = None
                    
                    if "__" in id_str:
                        idx_str, campo_nome = id_str.split("__", 1)
                        idx = int(idx_str)
                        campo_alvo = campo_nome
                    else:
                        idx = int(id_str)
                        if 0 <= idx < len(entries):
                            header = entries[idx].get("header")
                            cfg = MAPA_CAMPOS.get(header)
                            if isinstance(cfg, str):
                                campo_alvo = cfg
                    
                    if 0 <= idx < len(entries) and campo_alvo:
                        final_text = new_text.replace("\\n", "\n")
                        entries[idx]["values"][campo_alvo] = final_text
                        updates += 1
                        
                except ValueError:
                    pass

    with open(arquivo_json, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"✅ Sucesso! {updates} campos atualizados.")
    print("👉 Agora faça o Rebuild no TBLED!")

def main():
    print("--- 🐢 BRIDGE UNIVERSAL V12 (Quest Update) ---")
    arquivo = selecionar_arquivo()
    if arquivo:
        print(f"\nArquivo: {arquivo}")
        print("1. Exportar")
        print("2. Importar")
        op = input("Opção: ")
        if op == '1': json_to_txt(arquivo)
        elif op == '2': txt_to_json(arquivo)

if __name__ == "__main__":
    main()