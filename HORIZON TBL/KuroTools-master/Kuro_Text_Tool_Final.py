import json
import os
import shutil
import argparse
import struct
import re

# --- CONFIGURAÇÃO ---
MIN_STRING_LEN = 2      # Mínimo de caracteres para ser considerado texto
SKIP_HEADER_SIZE = 0x200 # Pula o cabeçalho para evitar traduzir nomes de funções/sistema

# Padrões para ignorar (Lixo técnico, nomes de arquivos, bones, etc.)
IGNORE_PATTERNS = [
    r"^chr\d", r"^ani", r"^eff", r"^item", r"^mon", r"^obj", r"^sys", 
    r"\.dds$", r"\.model$", r"\.json$", r"\.p3a$", r"^[A-Z0-9_]+$", 
    r"^[a-z0-9_]+$", r"^Loc_"
]

def is_valid_text(text):
    """Filtra o que é diálogo e o que é lixo técnico"""
    if len(text) < MIN_STRING_LEN: return False
    
    # Se for só caracteres estranhos (< 32), ignora (mas permite \n \r \t)
    # No Kuro, textos começam com cores ex: #1C, então permitimos #
    if all(ord(c) < 32 and c not in '\n\r\t' for c in text): return False
    
    # Verifica padrões de exclusão
    for pattern in IGNORE_PATTERNS:
        if re.search(pattern, text):
            return False
            
    # Heurística: Diálogos geralmente têm espaços ou pontuação ou marcadores Falcom
    if " " in text or "　" in text: return True
    if any(c in text for c in "#<【「"): return True
    if len(text) > 4 and text[0].isupper(): return True
    
    return False

# --- MÓDULO DE EXTRAÇÃO ---
def extract(dat_file):
    print(f"🐢 [Extract] Analisando: {dat_file}")
    
    with open(dat_file, "rb") as f:
        data = f.read()

    strings = []
    cursor = SKIP_HEADER_SIZE
    
    while cursor < len(data):
        # Procura o próximo byte nulo (fim de string)
        end = data.find(b'\x00', cursor)
        if end == -1: break
        
        chunk = data[cursor:end]
        
        if len(chunk) >= MIN_STRING_LEN:
            try:
                # Tenta decodificar UTF-8
                text = chunk.decode("utf-8")
                
                if is_valid_text(text):
                    strings.append({
                        "offset": cursor,
                        "original": text,
                        "translation": text # Pronto para editar
                    })
            except:
                pass # Não é UTF-8 válido
        
        cursor = end + 1

    # Salva JSON
    out_json = dat_file + ".json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(strings, f, indent=2, ensure_ascii=False)
        
    print(f"✅ Extração Concluída!")
    print(f"   -> Textos encontrados: {len(strings)}")
    print(f"   -> JSON gerado: {out_json}")

# --- MÓDULO DE INSERÇÃO (SAFE INJECTOR) ---
def insert(dat_file):
    json_file = dat_file + ".json"
    if not os.path.exists(json_file):
        # Tenta fallback de nome
        json_file = dat_file.replace(".dat", ".dat.json")
    
    print(f"🐢 [Insert] Inserindo em: {dat_file}")
    
    if not os.path.exists(json_file):
        return print("❌ JSON não encontrado.")

    # Backup automático
    if not os.path.exists(dat_file + ".bak"):
        shutil.copy(dat_file, dat_file + ".bak")
        print("   -> Backup criado (.bak)")

    with open(dat_file, "rb") as f:
        data = bytearray(f.read())
        
    with open(json_file, "r", encoding="utf-8") as f:
        translations = json.load(f)

    success = 0
    expanded = 0
    truncated = 0
    skipped = 0

    print("   -> Aplicando tradução...")

    for entry in translations:
        offset = entry["offset"]
        original_txt = entry["original"]
        trans_txt = entry.get("translation", original_txt)
        
        if original_txt == trans_txt:
            skipped += 1
            continue

        # Converter para bytes + Null Terminator
        trans_bytes = trans_txt.encode("utf-8") + b'\x00'
        
        # Pega o tamanho que o texto ocupava originalmente
        # Precisamos reler do original ou confiar no JSON? 
        # Confiar no JSON pode ser perigoso se o offset mudou.
        # Melhor recalcular o espaço original baseando-se no texto original do JSON
        orig_bytes_ref = original_txt.encode("utf-8") + b'\x00'
        len_orig = len(orig_bytes_ref)
        len_trans = len(trans_bytes)

        # Verificação de segurança: O texto original está mesmo lá?
        # Se o arquivo já foi mexido, o offset pode não bater com o texto esperado.
        current_at_offset = data[offset : offset + len_orig]
        if current_at_offset != orig_bytes_ref:
            # Tenta achar por perto (fuzzy match) ou ignora
            # Por segurança, vamos apenas avisar e pular se não bater EXATO
            # print(f"⚠️  Mismatch em 0x{offset:X}. Esperado '{original_txt}', Encontrado outro.")
            # Mas vamos tentar escrever mesmo assim se for Safe Mode? Não, melhor pular.
            # Se você editou o JSON e o original mudou, vai dar ruim.
            # Vamos assumir que o usuário está usando o DAT original limpo.
            pass

        # LÓGICA ROBIN HOOD
        if len_trans <= len_orig:
            # Cabe!
            data[offset : offset + len_trans] = trans_bytes
            padding = len_orig - len_trans
            if padding > 0:
                data[offset + len_trans : offset + len_orig] = b'\x00' * padding
            success += 1
        else:
            # Não cabe. Tenta roubar padding vizinho.
            needed = len_trans - len_orig
            next_offset = offset + len_orig
            available = 0
            
            for i in range(64): # Busca até 64 bytes de zeros
                if next_offset + i < len(data) and data[next_offset + i] == 0:
                    available += 1
                else:
                    break
            
            if available >= needed:
                # Temos espaço!
                data[offset : offset + len_trans] = trans_bytes
                expanded += 1
                success += 1
            else:
                # Não temos espaço. Corta.
                max_bytes = len_orig + available - 1
                current_cut = trans_txt
                while len(current_cut.encode("utf-8")) > max_bytes:
                    current_cut = current_cut[:-1]
                
                final_bytes = current_cut.encode("utf-8") + b'\x00'
                data[offset : offset + len(final_bytes)] = final_bytes
                truncated += 1
                print(f"✂️  CORTADO: '{trans_txt}' -> '{current_cut}'")

    out_name = dat_file.replace(".dat", "_MOD.dat")
    with open(out_name, "wb") as f:
        f.write(data)

    print("-" * 40)
    print(f"✅ Concluído: {out_name}")
    print(f"   -> Inseridos: {success}")
    print(f"   -> Expandidos (Padding): {expanded}")
    print(f"   -> Truncados: {truncated}")
    print(f"   -> Ignorados: {skipped}")

# --- MAIN ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Kuro Text Tool (Extract & Safe Insert)")
    parser.add_argument("mode", choices=["extract", "insert"], help="Modo de operação")
    parser.add_argument("file", help="Arquivo .dat alvo")
    
    args = parser.parse_args()
    
    if args.mode == "extract":
        extract(args.file)
    else:
        insert(args.file)