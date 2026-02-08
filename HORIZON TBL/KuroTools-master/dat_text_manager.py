import json
import os
import argparse
import re

# Configuração de Sensibilidade
MIN_LENGTH = 3  # Mínimo de caracteres para considerar texto
# Caracteres que indicam que é provavelmente um código/asset e não diálogo
IGNORE_PATTERNS = [
    r"^chr\d", r"^ani", r"^eff", r"^item", r"^mon", r"^obj", r"^sys", 
    r"\.dds$", r"\.model$", r"^[A-Z0-9_]+$" # Ignora UPPERCASE_ONLY (geralmente flags)
]

def init_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Extrator de Texto para .dat (Modo Seguro/In-Place)")
    parser.add_argument("mode", choices=["extract", "insert"], help="extract ou insert")
    parser.add_argument("file", help="Arquivo .dat ou .json")
    return parser

def is_valid_text(text):
    # Filtra lixo e nomes de arquivos internos
    if len(text) < MIN_LENGTH: return False
    if any(ord(c) < 32 and c != '\n' and c != '\r' for c in text): return False # Controles estranhos
    
    # Filtra padrões de assets (opcional, pode comentar se quiser ver tudo)
    for pattern in IGNORE_PATTERNS:
        if re.search(pattern, text):
            return False
            
    return True

def extract(filename):
    print(f"🐢 [Extração] Lendo textos de: {filename}")
    
    with open(filename, "rb") as f:
        data = f.read()

    strings = []
    current_bytes = bytearray()
    start_offset = 0
    
    i = 0
    while i < len(data):
        byte = data[i]
        
        if byte == 0: # Null Terminator encontrado
            if current_bytes:
                try:
                    # Tenta decodificar UTF-8
                    text = current_bytes.decode("utf-8")
                    
                    if is_valid_text(text):
                        strings.append({
                            "offset": start_offset,
                            "max_len": len(current_bytes), # Limite de tamanho para reinserção
                            "original": text,
                            "translation": text # Cópia para editar
                        })
                except UnicodeDecodeError:
                    pass # Não era texto válido
                
                current_bytes = bytearray()
            
            start_offset = i + 1 # Próximo possível início
        else:
            if not current_bytes:
                start_offset = i
            current_bytes.append(byte)
        
        i += 1

    # Salva JSON
    out_name = filename + ".json"
    with open(out_name, "w", encoding="utf-8") as f:
        json.dump(strings, f, ensure_ascii=False, indent="\t")
    
    print(f"🐢 [Sucesso] {len(strings)} linhas extraídas para {out_name}")
    print("⚠️ ATENÇÃO: Ao traduzir, NÃO ultrapasse o tamanho original (max_len)!")

def insert(filename):
    # Filename esperado: c2600.dat.json -> alvo c2600.dat
    json_path = filename
    target_dat = filename.replace(".json", "")
    
    if not os.path.exists(target_dat):
        print(f"❌ Arquivo original {target_dat} não encontrado para base.")
        return

    print(f"🐢 [Inserção] Aplicando tradução em: {target_dat}")
    
    with open(json_path, "r", encoding="utf-8") as f:
        entries = json.load(f)
        
    with open(target_dat, "r+b") as f: # Abre modo Leitura+Escrita Binária
        for entry in entries:
            offset = entry["offset"]
            max_len = entry["max_len"]
            new_text = entry["translation"]
            
            # Codifica para bytes
            new_bytes = new_text.encode("utf-8")
            
            if len(new_bytes) > max_len:
                print(f"🚨 [ERRO] Texto muito longo no offset {offset}!")
                print(f"   Orig: {entry['original']} ({max_len} bytes)")
                print(f"   Novo: {new_text} ({len(new_bytes)} bytes)")
                print("   -> Ignorando esta linha para não quebrar o jogo.")
                continue
            
            # Vai até o local e escreve
            f.seek(offset)
            f.write(new_bytes)
            
            # Preenche o resto com 00 (Null) se sobrou espaço
            padding = max_len - len(new_bytes)
            f.write(b'\x00' * padding)

    print(f"🐢 [Sucesso] Arquivo .dat atualizado!")

def main():
    parser = init_argparse()
    args = parser.parse_args()
    
    if args.mode == "extract":
        extract(args.file)
    else:
        insert(args.file)

if __name__ == "__main__":
    main()