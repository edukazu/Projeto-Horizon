import os
import glob

def is_text_readable(data_chunk):
    """
    Tenta identificar se um bloco de dados contém frases reais em UTF-8.
    Retorna a contagem de 'frases prováveis'.
    """
    try:
        # Tenta decodificar ignorando erros
        text = data_chunk.decode("utf-8", errors="ignore")
        
        # Divide por null terminator (padrão em arquivos binários)
        lines = text.split('\x00')
        
        valid_sentences = 0
        for line in lines:
            # Critério: Tamanho > 5 e caracteres variados (não apenas símbolos)
            if len(line) > 5:
                # Se tivermos caracteres japoneses comuns ou pontuação de diálogo
                # Range Hiragana/Katakana/Kanji ou pontuação básica
                if any(ord(c) > 0x0080 for c in line) or "..." in line:
                    valid_sentences += 1
                    
        return valid_sentences
    except:
        return 0

def scan_folder(extension=".dat"):
    print(f"🐢 [Mass Scan] Iniciando varredura em *{extension}...")
    
    files = glob.glob(f"*{extension}")
    if not files:
        print("❌ Nenhum arquivo encontrado nesta pasta.")
        return

    scenario_candidates = []
    
    print(f"📊 Total de arquivos para analisar: {len(files)}\n")
    print("-" * 50)
    print(f"{'ARQUIVO':<20} | {'TIPO HEADER':<10} | {'SCORE TEXTO':<10} | {'STATUS'}")
    print("-" * 50)

    for file in files:
        try:
            with open(file, "rb") as f:
                header = f.read(4)
                
                # Lê uma amostra generosa do meio do arquivo para buscar texto
                # Pular o início que geralmente é só ponteiros
                f.seek(0)
                full_content = f.read() 
                
                # Análise
                header_str = header.decode("ascii", errors="ignore")
                text_score = is_text_readable(full_content)
                
                status = ""
                if text_score > 50: # Se achar mais de 50 frases prováveis
                    status = "✅ TEXTO ENCONTRADO!"
                    scenario_candidates.append((file, text_score))
                elif header == b"#scp":
                    status = "⚙️ Script Lógico"
                else:
                    status = "📦 Binário/Outro"

                # Só imprime se for interessante (Script ou Texto)
                if header == b"#scp" or text_score > 0:
                     print(f"{file:<20} | {header_str:<10} | {text_score:<10} | {status}")

        except Exception as e:
            print(f"Erro ao ler {file}: {e}")

    print("-" * 50)
    print("\n🏆 Top 5 Candidatos a Tradução:")
    # Ordena pelos que tem mais texto
    scenario_candidates.sort(key=lambda x: x[1], reverse=True)
    
    for cand in scenario_candidates[:5]:
        print(f"   📂 {cand[0]} (Score: {cand[1]})")

if __name__ == "__main__":
    scan_folder()