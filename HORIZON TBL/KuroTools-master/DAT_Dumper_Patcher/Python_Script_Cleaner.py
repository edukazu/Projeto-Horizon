import os

def clean_python_script():
    filename = "sys_event_MOD.py"  # Troque para sys_event.py se esse for o seu arquivo base antes de compilar
    output_name = "sys_event_MOD_clean.py"
    
    print(f"🐢 [Script Cleaner] Limpando formatações japonesas em: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado. Verifique o nome do arquivo.")
        return

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # Temos duas formas que essa sujeira aparece no seu arquivo:
    # 1. Escapada dupla (linha 15973)
    # 2. Caractere literal invisível (linha 15449)
    
    # Vamos trocar o ideograma japonês por 2 espaços normais (para manter um bom alinhamento)
    replacement = "  "
    
    # Contador de ocorrências para o log
    count1 = content.count("\\u3000")
    count2 = content.count("\u3000")
    
    if count1 == 0 and count2 == 0:
        print("   ✅ Nenhuma sujeira encontrada. O arquivo já está limpo!")
        return

    # Realizando as substituições
    content = content.replace("\\u3000", replacement)
    content = content.replace("\u3000", replacement)

    # Salvando o novo arquivo
    with open(output_name, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"   🧹 Sucesso! Substituídas {count1} tags '\\u3000' e {count2} caracteres literais.")
    print(f"   📁 Arquivo gerado: {output_name}")
    print("   -> Renomeie este arquivo limpo para o nome original e compile com o dat2py!")

if __name__ == "__main__":
    clean_python_script()