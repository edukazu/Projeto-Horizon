import os
import argparse
import sys

def search_recursive(root_dir, search_term):
    print(f"🐢 [Hunter v2] Iniciando varredura profunda...")
    print(f"   🔎 Procurando por: \"{search_term}\"")
    print(f"   📂 Diretório Raiz: {root_dir}")
    print("-" * 60)

    # Converte o termo de busca para bytes (UTF-8 é o padrão do Kuro)
    try:
        target_bytes = search_term.encode("utf-8")
    except Exception as e:
        print(f"❌ Erro ao codificar o texto: {e}")
        return

    total_hits = 0
    files_with_hits = 0

    # Varre todas as pastas e subpastas
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            # Filtra apenas .tbl e .dat
            if file.lower().endswith((".tbl", ".dat")):
                filepath = os.path.join(root, file)
                
                try:
                    with open(filepath, "rb") as f:
                        content = f.read()

                    # Busca a sequência de bytes dentro do arquivo
                    offsets = []
                    start = 0
                    while True:
                        idx = content.find(target_bytes, start)
                        if idx == -1:
                            break
                        offsets.append(idx)
                        start = idx + 1

                    # Se achou algo, imprime
                    if offsets:
                        # Caminho relativo para ficar mais bonito no print
                        rel_path = os.path.relpath(filepath, root_dir)
                        print(f"✅ ENCONTRADO EM: {rel_path}")
                        
                        for off in offsets:
                            print(f"   📍 Offset: 0x{off:X}")
                        
                        print("-" * 40)
                        total_hits += len(offsets)
                        files_with_hits += 1

                except Exception as e:
                    print(f"⚠️ Erro ao ler {file}: {e}")

    print("=" * 60)
    print(f"🐢 RESUMO DA CAÇADA:")
    print(f"   Frase: \"{search_term}\"")
    print(f"   Total de Ocorrências: {total_hits}")
    print(f"   Arquivos Afetados: {files_with_hits}")
    
    if total_hits == 0:
        print("\n💡 Dica: Se não achou, verifique se a frase no jogo não tem quebras de linha (\\n)")
        print("   ou se está escrita de forma ligeiramente diferente.")

def main():
    parser = argparse.ArgumentParser(description="Caçador Recursivo de Frases em TBL/DAT")
    parser.add_argument("query", help="A frase exata que você quer encontrar (entre aspas)")
    parser.add_argument("--path", default=".", help="Pasta para começar a busca (Padrão: Raiz)")
    
    args = parser.parse_args()

    if not args.query:
        print("❌ Você precisa digitar o texto que quer procurar!")
        print("   Exemplo: python Kuro_Hunter_v2.py \"Rean Schwarzer\"")
        return

    search_recursive(args.path, args.query)

if __name__ == "__main__":
    main()