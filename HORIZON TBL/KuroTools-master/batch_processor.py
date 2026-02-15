import os
import shutil
import subprocess
import sys

def main():
    # Caminho base onde este script está localizado (KuroTools-master)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Definição das pastas
    folder_input = os.path.join(base_dir, "BATCH_INPUT")
    folder_scripts = os.path.join(base_dir, "BATCH_SCRIPTS")
    folder_jsons = os.path.join(base_dir, "BATCH_JSONS")
    
    # Definição dos scripts externos
    script_dat2py = os.path.join(base_dir, "dat2py.py")
    script_manager = os.path.join(base_dir, "Kuro_Python_Manager_v2.py")

    # 1. Cria as pastas se não existirem
    for folder in [folder_input, folder_scripts, folder_jsons]:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"[SETUP] Verificado/Criado: {folder}")

    # 2. Processar arquivos .dat (dat2py)
    print("\n" + "="*50)
    print("ETAPA 1: Convertendo .dat para .py")
    print("="*50)
    
    arquivos_dat = [f for f in os.listdir(folder_input) if f.lower().endswith(".dat")]
    
    if not arquivos_dat:
        print(f"[AVISO] Nenhum arquivo .dat encontrado em: {folder_input}")
    
    for arquivo in arquivos_dat:
        caminho_entrada = os.path.join(folder_input, arquivo)
        print(f"Processando: {arquivo}...")
        
        # Executa o dat2py.py
        # O script dat2py deve ser executado com o CWD na pasta base para imports funcionarem
        try:
            subprocess.run([sys.executable, script_dat2py, caminho_entrada], cwd=base_dir, check=True)
        except subprocess.CalledProcessError as e:
            print(f"[ERRO] Falha ao executar dat2py em {arquivo}: {e}")
            continue

        # O arquivo gerado provavelmente tem o mesmo nome base, mas extensão .py
        # E é gerado na pasta base (conforme instrução: "jogar o arquivo gerado na mesma pasta dele")
        nome_base = os.path.splitext(arquivo)[0]
        nome_py_esperado = nome_base + ".py"
        caminho_py_gerado = os.path.join(base_dir, nome_py_esperado)
        
        # Verifica se o arquivo foi criado
        if os.path.exists(caminho_py_gerado):
            destino_py = os.path.join(folder_scripts, nome_py_esperado)
            
            # Remove se já existir no destino para evitar erro ao mover
            if os.path.exists(destino_py):
                os.remove(destino_py)
                
            shutil.move(caminho_py_gerado, destino_py)
            print(f"   -> Gerado e movido para BATCH_SCRIPTS: {nome_py_esperado}")
        else:
            print(f"[ERRO] Arquivo de saída não encontrado: {caminho_py_gerado}")

    # 3. Extrair JSONs (Kuro_Python_Manager_v2)
    print("\n" + "="*50)
    print("ETAPA 2: Extraindo JSONs dos scripts .py")
    print("="*50)
    
    arquivos_py = [f for f in os.listdir(folder_scripts) if f.lower().endswith(".py")]
    
    if not arquivos_py:
        print(f"[AVISO] Nenhum arquivo .py encontrado em: {folder_scripts}")

    for arquivo in arquivos_py:
        caminho_script = os.path.join(folder_scripts, arquivo)
        print(f"Extraindo de: {arquivo}...")
        
        # Executa o Kuro_Python_Manager_v2.py extract
        try:
            subprocess.run([sys.executable, script_manager, "extract", caminho_script], cwd=base_dir, check=True)
        except subprocess.CalledProcessError as e:
            print(f"[ERRO] Falha ao extrair JSON de {arquivo}: {e}")
            continue
            
        # O Manager v2 salva o json como arquivo.py.json na mesma pasta do arquivo de entrada (BATCH_SCRIPTS)
        nome_json_esperado = arquivo + ".json"
        caminho_json_gerado = os.path.join(folder_scripts, nome_json_esperado)
        
        if os.path.exists(caminho_json_gerado):
            destino_json = os.path.join(folder_jsons, nome_json_esperado)
            
            if os.path.exists(destino_json):
                os.remove(destino_json)
                
            shutil.move(caminho_json_gerado, destino_json)
            print(f"   -> JSON extraído e movido para BATCH_JSONS: {nome_json_esperado}")
        else:
            print(f"[ERRO] JSON não foi gerado para: {arquivo}")

    print("\n" + "="*50)
    print("Processo Automatizado Concluído!")
    input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()