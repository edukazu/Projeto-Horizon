import re

def analyze_decompiled_script(filename):
    print(f"🐢 [Script Analyzer] Inspecionando: {filename}")
    
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Procura por textos conhecidos (Prova de Vida)
    target = "What is that?"
    if target in content:
        print(f"✅ SUCESSO! O texto '{target}' ESTÁ no arquivo!")
        # Mostra o contexto (linhas ao redor)
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if target in line:
                print(f"   Linha {i+1}: {line.strip()}")
    else:
        print(f"❌ O texto '{target}' NÃO está no arquivo como texto plano.")
        print("   Isso confirma que ele está sendo referenciado por ID (Número).")

    # 2. Verifica se há listas de strings no final
    if "strings =" in content or "str_slots" in content:
        print("✅ Encontrei uma definição de lista de strings!")
    else:
        print("⚠️ Não encontrei lista de strings explícita.")

    # 3. Analisa os comandos mais frequentes
    print("   -> Comandos mais usados:")
    matches = re.findall(r"(\w+)\(", content)
    from collections import Counter
    top_cmds = Counter(matches).most_common(10)
    for cmd, count in top_cmds:
        print(f"      {cmd}: {count} vezes")

if __name__ == "__main__":
    analyze_decompiled_script("d6010.py")