import json
import os
import argparse
import re
import glob
from concurrent.futures import ThreadPoolExecutor

# Configuração de Sensibilidade
MIN_LENGTH = 3  # Mínimo de caracteres
IGNORE_PATTERNS = [
    r"^chr\d", r"^ani", r"^eff", r"^item", r"^mon", r"^obj", r"^sys", 
    r"\.dds$", r"\.model$", r"^[A-Z0-9_]+$", # Flags
    r"^[a-z0-9_]+$" # IDs internos minúsculos (ex: c2600_monitor_gl)
]

def init_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Extrator de Texto em Massa para .dat (Modo Seguro)")
    parser.add_argument("mode", choices=["extract", "insert", "extract_all", "insert_all"], 
                        help="Modos: extract/insert (arquivo único) ou extract_all/insert_all (pasta toda)")
    parser.add_argument("target", nargs="?", help="Arquivo alvo (para modo único) ou Pasta (para modo all)")
    return parser

def is_valid_text(text):
    if len(text) < MIN_LENGTH: return False
    # Filtra controles estranhos, mas permite quebras de linha
    if any(ord(c) < 32 and c not in '\n\r\t' for c in text): return False 
    
    # Filtra padrões ignorados
    for pattern in IGNORE_PATTERNS:
        if re.search(pattern, text):
            return False
            
    # Filtra sequências repetitivas (ex: "RRRRR")
    if len(set(text)) == 1 and len(text) > 3: return False
    
    return True

def process_extract(filename):
    """Processa um único arquivo para extração."""
    try:
        with open(filename, "rb") as f:
            data = f.read()

        strings = []
        current_bytes = bytearray()
        start_offset = 0
        
        i = 0
        while i < len(data):
            byte = data[i]
            if byte == 0: # Null Terminator
                if current_bytes:
                    try:
                        text = current_bytes.decode("utf-8")
                        if is_valid_text(text):
                            strings.append({
                                "offset": start_offset,
                                "max_len": len(current_bytes),
                                "original": text,
                                "translation": text
                            })
                    except:
                        pass
                    current_bytes = bytearray()
                start_offset = i + 1
            else:
                if not current_bytes: start_offset = i
                current_bytes.append(byte)
            i += 1

        # Só salva se tiver conteúdo relevante (> 5 strings)
        if len(strings) > 5:
            out_name = filename + ".json"
            with open(out_name, "w", encoding="utf-8") as f:
                json.dump(strings, f, ensure_ascii=False, indent="\t")
            print(f"✅ [Extraído] {filename} -> {len(strings)} linhas.")
            return True
        else:
            return False
            
    except Exception as e:
        print(f"❌ Erro em {filename}: {e}")
        return False

def process_insert(json_filename):
    """Processa um JSON para inserir no .dat original."""
    target_dat = json_filename.replace(".json", "")
    
    if not os.path.exists(target_dat):
        print(f"⚠️ Original não encontrado: {target_dat}")
        return

    try:
        with open(json_filename, "r", encoding="utf-8") as f:
            entries = json.load(f)
            
        with open(target_dat, "r+b") as f:
            for entry in entries:
                if entry["translation"] == entry["original"]:
                    continue # Pula não traduzidos
                
                offset = entry["offset"]
                max_len = entry["max_len"]
                new_text = entry["translation"]
                
                new_bytes = new_text.encode("utf-8")
                
                if len(new_bytes) > max_len:
                    print(f"🚨 [Tamanho Excedido] {target_dat} @ {offset}: '{new_text}' é maior que o limite.")
                    continue
                
                f.seek(offset)
                f.write(new_bytes)
                padding = max_len - len(new_bytes)
                f.write(b'\x00' * padding)
        
        print(f"💾 [Inserido] {target_dat} atualizado com sucesso.")
        
    except Exception as e:
        print(f"❌ Erro ao inserir {json_filename}: {e}")

def main():
    parser = init_argparse()
    args = parser.parse_args()
    
    # Define o alvo (arquivo ou diretório atual)
    target = args.target if args.target else "."
    
    if args.mode == "extract":
        process_extract(target)
        
    elif args.mode == "insert":
        process_insert(target)
        
    elif args.mode == "extract_all":
        print(f"🐢 [Batch] Iniciando extração em massa na pasta: {target}")
        files = glob.glob(os.path.join(target, "*.dat"))
        
        # Usa ThreadPool para agilizar (opcional, mas bom para muitos arquivos)
        with ThreadPoolExecutor() as executor:
            executor.map(process_extract, files)
            
        print("🐢 [Batch] Extração concluída!")

    elif args.mode == "insert_all":
        print(f"🐢 [Batch] Iniciando inserção em massa na pasta: {target}")
        # Procura por .dat.json
        files = glob.glob(os.path.join(target, "*.dat.json"))
        
        with ThreadPoolExecutor() as executor:
            executor.map(process_insert, files)
            
        print("🐢 [Batch] Inserção concluída!")

if __name__ == "__main__":
    main()