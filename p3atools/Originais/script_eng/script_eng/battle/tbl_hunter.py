import os
import glob
import argparse
import re

def init_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Caçador de Textos em Arquivos TBL/DAT")
    parser.add_argument("query", help="Texto que você procura (ex: 'Ferida', 'brother')")
    parser.add_argument("--exact", action="store_true", help="Busca exata (diferencia maiúsculas de minúsculas)")
    return parser

def search_in_file(filename, query, case_sensitive=False):
    with open(filename, "rb") as f:
        data = f.read()

    # Preparar a query
    if not case_sensitive:
        query = query.lower()

    results = []
    
    # Percorre o arquivo byte a byte procurando sequências de texto (Null Terminated Strings)
    current_bytes = bytearray()
    start_offset = 0
    in_string = False

    for i, byte in enumerate(data):
        if byte == 0: # Null Terminator (Fim da string)
            if current_bytes:
                try:
                    # 1. Tenta UTF-8 (Padrão Horizon)
                    text = current_bytes.decode("utf-8")
                except UnicodeDecodeError:
                    try:
                        # 2. Tenta Shift-JIS (Caso tenha algo legado)
                        text = current_bytes.decode("cp932")
                    except:
                        text = None

                if text:
                    # Verifica se o texto buscado está aqui
                    check_text = text if case_sensitive else text.lower()
                    
                    if query in check_text:
                        results.append({
                            "offset": start_offset,
                            "text": text
                        })
                
                current_bytes = bytearray()
                in_string = False
        else:
            if not in_string:
                start_offset = i
                in_string = True
            current_bytes.append(byte)

    return results

def main():
    parser = init_argparse()
    args = parser.parse_args()

    print(f"🐢 [Hunter] Procurando por: '{args.query}'")
    print("-" * 60)

    # Busca em .tbl e .dat (caso tenha sobrado algum dat)
    files = glob.glob("*.tbl") + glob.glob("*.dat")
    
    found_total = 0

    for file in files:
        try:
            hits = search_in_file(file, args.query, args.exact)
            
            if hits:
                print(f"📂 ARQUIVO: {file}")
                for hit in hits:
                    offset_hex = f"0x{hit['offset']:X}"
                    # Destaca o texto encontrado para facilitar leitura
                    print(f"   📍 {offset_hex:<10} | \"{hit['text']}\"")
                print("-" * 60)
                found_total += len(hits)
        except Exception as e:
            print(f"❌ Erro ao ler {file}: {e}")

    if found_total == 0:
        print("🐢 Nenhuma ocorrência encontrada. Verifique se a grafia está correta.")
    else:
        print(f"🐢 Busca concluída! {found_total} ocorrências encontradas.")

if __name__ == "__main__":
    main()