import re
import json
import argparse
import os

# Versão 2.0: Com proteção automática de aspas (Auto-Escaping)

# Padrão para encontrar strings dentro do código Python gerado pelo decompiler
STRING_PATTERN = r'(["\'])(.*?)\1'

IGNORE_LIST = [
    "INT", "FLOAT", "UNDEF", "BYTE", "Word", "String", "name", "input_args", "output_args",
    "CallFunction", "Jump", "Return", "RunScript", "LoadVar", "AssignVar", "CMP", 
    "OP_", "AV_", "is_", "sys", "chr", "btl", "ev", "f", "d6010", "array2", "structs",
    "system", "helper", "chip", "camera", "effect", "sound"
]

def is_dialogue(text):
    if len(text) < 2: return False
    if text in IGNORE_LIST: return False
    if text.isidentifier(): return False
    # Detecta marcadores de cores ou quebras de linha comuns em diálogos
    if "#" in text or "<" in text or "\\n" in text: return True
    # Detecta pontuação ou espaços
    if " " in text or "　" in text: return True
    if any(c in text for c in ".,?!…「」"): return True
    return False

def extract_from_py(py_file):
    print(f"[Kuro] [Manager v2] Extraindo de: {py_file}")
    
    with open(py_file, "r", encoding="utf-8") as f:
        content = f.read()

    matches = []
    seen = set()
    
    for match in re.finditer(STRING_PATTERN, content):
        quote_type = match.group(1) # " ou '
        text = match.group(2)
        
        # O decompiler escapa aspas com \. Precisamos remover para o JSON ficar limpo.
        # Ex: "Dito \"Olá\"" -> JSON: Dito "Olá"
        clean_text = text.replace(f"\\{quote_type}", quote_type)
        
        if is_dialogue(clean_text):
            if clean_text not in seen:
                matches.append({
                    "original": clean_text,
                    "translation": clean_text, # Começa igual
                    "quote_type": quote_type
                })
                seen.add(clean_text)

    out_json = py_file + ".json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(matches, f, indent=2, ensure_ascii=False)
        
    print(f"[OK] Extração concluída: {len(matches)} frases únicas.")
    print(f"   -> Edite o arquivo: {out_json}")

def insert_into_py(py_file):
    print(f"[Kuro] [Manager v2] Injetando em: {py_file}")
    
    json_file = py_file + ".json"
    if not os.path.exists(json_file):
        return print("[ERRO] JSON não encontrado.")

    with open(py_file, "r", encoding="utf-8") as f:
        content = f.read()
        
    with open(json_file, "r", encoding="utf-8") as f:
        translations = json.load(f)

    count = 0
    for entry in translations:
        original = entry["original"]
        translated = entry["translation"]
        quote = entry["quote_type"]
        
        if original == translated: continue
        
        # 1. Reconstruir a string ORIGINAL como ela aparece no código (com escapes)
        # Se o quote for ", e o texto original tinha ", ele estava como \"
        esc_original = original.replace(quote, f"\\{quote}")
        target_str = f"{quote}{esc_original}{quote}"
        
        # 2. Preparar a tradução com SEGURANÇA (Auto-Escaping)
        # Se a tradução tiver o mesmo tipo de aspas que envolvem a string, escapamos.
        esc_translated = translated.replace(quote, f"\\{quote}")
        replacement_str = f"{quote}{esc_translated}{quote}"
        
        # 3. Substituição segura
        if target_str in content:
            content = content.replace(target_str, replacement_str)
            count += 1

    out_py = py_file.replace(".py", "_MOD.py")
    with open(out_py, "w", encoding="utf-8") as f:
        f.write(content)
        
    print("-" * 50)
    print(f"[OK] Script Modificado: {out_py}")
    print(f"   -> Frases traduzidas: {count}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["extract", "insert"], help="extract ou insert")
    parser.add_argument("file", help="Arquivo .py")
    args = parser.parse_args()
    
    if args.mode == "extract":
        extract_from_py(args.file)
    else:
        insert_into_py(args.file)