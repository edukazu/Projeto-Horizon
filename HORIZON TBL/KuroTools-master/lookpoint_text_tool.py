import argparse
import os

def extract_text(dump_file, output_txt):
    print(f"🐢 Extraindo textos de {dump_file} para {output_txt}...")
    
    try:
        with open(dump_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo {dump_file} não encontrado.")
        return

    count = 0
    with open(output_txt, 'w', encoding='utf-8') as out:
        for line in lines:
            # Remove espaços em branco nas pontas
            line = line.strip()
            if not line: continue

            parts = line.split('|')
            
            # O formato parece ser: Tabela|ID|FieldIndex|||Texto
            # Queremos apenas quando FieldIndex (índice 2) for '2' (text3)
            if len(parts) >= 6 and parts[2] == '2':
                entry_id = parts[1]
                # Pega o texto (junta o resto caso o texto contenha pipes)
                text = "|".join(parts[5:])
                
                out.write(f"ID: {entry_id}\n")
                out.write(f"Original: {text}\n")
                out.write(f"Translation: {text}\n")
                out.write("-" * 50 + "\n")
                count += 1
                
    print(f"✅ Extração concluída! {count} linhas extraídas.")

def insert_text(dump_file, translation_txt, output_file):
    print(f"🐢 Inserindo traduções de {translation_txt} em {dump_file}...")
    
    translations = {}
    current_id = None
    
    # Carregar traduções do arquivo de texto
    try:
        with open(translation_txt, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line.startswith("ID: "):
                    current_id = line.split("ID: ")[1]
                elif line.startswith("Translation: "):
                    if current_id is not None:
                        # Pega tudo depois de "Translation: "
                        trans_text = line.split("Translation: ", 1)[1]
                        translations[current_id] = trans_text
                        current_id = None
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo de tradução {translation_txt} não encontrado.")
        return

    # Ler o dump original e substituir
    try:
        with open(dump_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo dump {dump_file} não encontrado.")
        return

    count = 0
    with open(output_file, 'w', encoding='utf-8') as out:
        for line in lines:
            clean_line = line.strip()
            parts = clean_line.split('|')
            
            # Verifica se é uma linha alvo (FieldIndex == 2)
            if len(parts) >= 6 and parts[2] == '2':
                entry_id = parts[1]
                if entry_id in translations:
                    # Reconstrói a linha: Tabela|ID|2|||NovoTexto
                    # Mantém as primeiras 5 partes (índices 0 a 4) inalteradas
                    prefix = "|".join(parts[:5])
                    new_text = translations[entry_id]
                    out.write(f"{prefix}|{new_text}\n")
                    count += 1
                else:
                    out.write(line)
            else:
                out.write(line)
                
    print(f"✅ Inserção concluída! {count} linhas atualizadas em {output_file}.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ferramenta para extrair/inserir textos do dump_lookpoint.txt (text3)")
    parser.add_argument('mode', choices=['extract', 'insert'], help="Modo: 'extract' para criar o txt de tradução, 'insert' para aplicar a tradução")
    parser.add_argument('dump_file', help="Arquivo dump original (ex: dump_lookpoint.txt)")
    parser.add_argument('translation_file', help="Arquivo de tradução (ex: traducao.txt)")
    parser.add_argument('--output', default='dump_lookpoint_new.txt', help="Arquivo de saída (apenas para insert)")
    
    args = parser.parse_args()
    
    if args.mode == 'extract':
        extract_text(args.dump_file, args.translation_file)
    elif args.mode == 'insert':
        insert_text(args.dump_file, args.translation_file, args.output)
