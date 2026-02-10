import os
import subprocess
import shutil

# Configurações
INPUT_FOLDER = "BATCH_INPUT"
OUTPUT_FOLDER = "BATCH_JSONS"
TEMP_FOLDER = "BATCH_SCRIPTS"

def setup_folders():
    for folder in [INPUT_FOLDER, OUTPUT_FOLDER, TEMP_FOLDER]:
        if not os.path.exists(folder):
            os.makedirs(folder)

def run_command(command_list):
    # A MÁGICA: Forçar o ambiente a usar UTF-8
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONLEGACYWINDOWSSTDIO"] = "utf-8"
    
    try:
        # Passamos o 'env' modificado para o subprocesso
        result = subprocess.run(
            command_list, 
            check=True, 
            capture_output=True, 
            text=True, 
            encoding="utf-8", # Garante leitura correta
            env=env 
        )
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def process_batch():
    print("[Kuro Batch Factory v3] Iniciando producao em massa (Modo UTF-8)...")
    setup_folders()

    files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith(".dat")]
    
    if not files:
        print(f"[AVISO] A pasta '{INPUT_FOLDER}' esta vazia!")
        return

    print(f"   [BOX] Total de arquivos na fila: {len(files)}")
    print("-" * 50)

    success_count = 0
    fail_count = 0

    for i, filename in enumerate(files):
        print(f"[PROCESSANDO] [{i+1}/{len(files)}]: {filename} ...")
        
        file_path = os.path.join(INPUT_FOLDER, filename)
        
        # --- PASSO 1: Decompile ---
        ok1, msg1 = run_command(["python", "dat2py.py", file_path])
        
        if not ok1:
            print(f"   [ERRO] Decompile falhou: {msg1}")
            fail_count += 1
            continue
            
        # O arquivo aparece na RAIZ. Vamos caçá-lo.
        base_name = os.path.splitext(filename)[0]
        # Possibilidades de nome gerado:
        candidates = [base_name + ".py", filename + ".py"]
        
        root_py_path = None
        for cand in candidates:
            if os.path.exists(cand):
                root_py_path = cand
                break
            
        if not root_py_path:
             print(f"   [ERRO] O arquivo .py nao foi gerado na raiz.")
             fail_count += 1
             continue

        # Move para pasta TEMP
        dest_py_path = os.path.join(TEMP_FOLDER, os.path.basename(root_py_path))
        if os.path.exists(dest_py_path):
            os.remove(dest_py_path)
        shutil.move(root_py_path, dest_py_path)

        # --- PASSO 2: Extract ---
        ok2, msg2 = run_command(["python", "Kuro_Python_Manager_v2.py", "extract", dest_py_path])
        
        if not ok2:
            print(f"   [ERRO] Extracao falhou: {msg2}")
            # Se falhar, tenta imprimir o erro para debug (pode ser encoding)
            try:
                print(f"   -> Detalhe: {msg2[:200]}...") 
            except:
                pass
            fail_count += 1
            continue

        # Move o JSON
        json_source_path = dest_py_path + ".json"
        json_filename = os.path.basename(dest_py_path) + ".json"
        
        if os.path.exists(json_source_path):
            final_json_path = os.path.join(OUTPUT_FOLDER, json_filename)
            if os.path.exists(final_json_path):
                os.remove(final_json_path)
                
            shutil.move(json_source_path, final_json_path)
            print(f"   [OK] JSON gerado.")
            success_count += 1
        else:
            print(f"   [AVISO] Script rodou mas JSON nao apareceu.")
            fail_count += 1

    print("-" * 50)
    print(f"RELATORIO FINAL:")
    print(f"   [OK] Sucesso: {success_count}")
    print(f"   [ERRO] Falhas:  {fail_count}")

if __name__ == "__main__":
    process_batch()