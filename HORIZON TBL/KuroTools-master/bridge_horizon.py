import json
import os
import tkinter as tk
from tkinter import filedialog

# --- CONFIGURAÇÃO HORIZON V2 ---
SEPARADOR = " ||| "
SEPARADOR_CAMPO = "__" # Separa o ID do Nome do Campo (ex: 100__description_1)

# Mapeamento: "NomeDaTabela": ["campo1", "campo2", ...]
# A chave deve ser EXATAMENTE o "name" que aparece em "headers" no JSON.
CONFIG_TABELAS = {
    "ItemTableData": ["name"],                    # t_item.json
    "SkillParam": ["name"],      # t_skill.json
    "ShardSkillParam": ["name"],   # t_shard_skill.json (NOVO!)
    "NameTableData": ["name"]                     # t_name.json (Geralmente útil)
}

def selecionar_arquivo():
    """Abre janela para escolher o arquivo JSON."""
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Selecione o arquivo JSON do Horizon (t_item.json, t_skill.json...)",
        filetypes=[("Arquivos JSON", "*.json"), ("Todos os arquivos", "*.*")]
    )
    return file_path

def carregar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_json(caminho, dados):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def detectar_tabela_alvo(dados_json):
    """
    Descobre qual tabela conhecida está presente no arquivo.
    Retorna: (nome_tabela, lista_de_campos, dados_da_tabela)
    """
    if "data" in dados_json and isinstance(dados_json["data"], list):
        for tabela in dados_json["data"]:
            nome = tabela.get("name")
            if nome in CONFIG_TABELAS:
                return nome, CONFIG_TABELAS[nome], tabela.get("data", [])
    return None, None, None

def exportar_para_txt(caminho_json):
    dados = carregar_json(caminho_json)
    
    nome_tabela, campos_alvo, lista_itens = detectar_tabela_alvo(dados)
    
    if not lista_itens:
        print(f"❌ Erro: Nenhuma tabela compatível encontrada neste JSON.")
        print(f"   (Tabelas suportadas: {list(CONFIG_TABELAS.keys())})")
        return

    nome_txt = os.path.splitext(caminho_json)[0] + ".txt"
    
    contador = 0
    with open(nome_txt, "w", encoding="utf-8") as f:
        print(f"🐢 Exportando tabela '{nome_tabela}'...")
        
        for item in lista_itens:
            item_id = item.get("id")
            if item_id is None: continue

            for campo in campos_alvo:
                texto = item.get(campo)
                
                # Só exporta se tiver texto
                if texto:
                    texto_limpo = str(texto).replace("\n", "\\n")
                    
                    # Se tiver mais de um campo configurado, usa o sufixo (ID__CAMPO)
                    # Se for só um (ex: Item), mantém o ID puro para compatibilidade, 
                    # ou podemos padronizar. Vamos padronizar:
                    # Se o campo for "name" e for o único, usa ID puro (estilo clássico).
                    # Caso contrário, usa ID__CAMPO.
                    
                    if len(campos_alvo) == 1 and campo == "name":
                        id_final = str(item_id)
                    else:
                        id_final = f"{item_id}{SEPARADOR_CAMPO}{campo}"

                    linha = f"{id_final}{SEPARADOR}{texto_limpo}\n"
                    f.write(linha)
                    contador += 1
    
    print(f"✅ Exportação concluída! {contador} linhas salvas em: {os.path.basename(nome_txt)}")

def importar_de_txt(caminho_json):
    nome_txt = os.path.splitext(caminho_json)[0] + ".txt"
    
    if not os.path.exists(nome_txt):
        print(f"❌ Erro: Arquivo TXT não encontrado ({os.path.basename(nome_txt)}).")
        return

    print("🐢 Lendo TXT e aplicando alterações...")
    
    # Carrega as traduções do TXT
    traducoes = {}
    with open(nome_txt, "r", encoding="utf-8") as f:
        for linha in f:
            if SEPARADOR in linha:
                parts = linha.strip().split(SEPARADOR, 1)
                if len(parts) == 2:
                    id_txt, texto_novo = parts
                    texto_recuperado = texto_novo.replace("\\n", "\n")
                    traducoes[id_txt] = texto_recuperado

    # Carrega o JSON Original
    dados = carregar_json(caminho_json)
    nome_tabela, campos_alvo, lista_itens = detectar_tabela_alvo(dados)
    
    if not lista_itens:
        print(f"❌ Erro: Tabela alvo não encontrada no JSON.")
        return

    # Aplica as traduções
    atualizados = 0
    for item in lista_itens:
        item_id = str(item.get("id"))
        
        # Tenta encontrar tradução para cada campo possível
        for campo in campos_alvo:
            # Chave 1: ID puro (ex: 100) - usado quando é só "name"
            # Chave 2: ID composto (ex: 100__description_1)
            
            chave_pura = item_id
            chave_composta = f"{item_id}{SEPARADOR_CAMPO}{campo}"
            
            if len(campos_alvo) == 1 and campo == "name":
                # Prioriza chave pura para item names
                if chave_pura in traducoes:
                    item[campo] = traducoes[chave_pura]
                    atualizados += 1
            else:
                # Usa chave composta para skills ou múltiplos campos
                if chave_composta in traducoes:
                    item[campo] = traducoes[chave_composta]
                    atualizados += 1

    # Salva o JSON modificado
    salvar_json(caminho_json, dados)
    print(f"✅ Importação concluída! {atualizados} campos atualizados no JSON.")

def main():
    print("--- 🐢 BRIDGE HORIZON V2 (Multi-Campos) ---")
    print("Suporte: t_item (name), t_skill (name, description_1)")
    
    arquivo = selecionar_arquivo()
    if arquivo:
        print(f"\nArquivo selecionado: {os.path.basename(arquivo)}")
        print("1. Exportar (JSON -> TXT)")
        print("2. Importar (TXT -> JSON)")
        
        op = input("Opção: ")
        
        if op == '1':
            exportar_para_txt(arquivo)
        elif op == '2':
            importar_de_txt(arquivo)
        else:
            print("Opção inválida.")
    else:
        print("Nenhum arquivo selecionado.")
    
    input("\nPressione Enter para sair...")

if __name__ == "__main__":
    main()