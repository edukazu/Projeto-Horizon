import os

def clean_orphan_slashes():
    filename = "sys_event_MOD.py"
    
    print(f"🐢 [Slash Cleaner] Caçando barras órfãs em: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado.")
        return

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # Contagem para o log
    # Em Python, "\\" procura por uma única barra invertida literal
    count = content.count("\\  ") + content.count("\\ ")
    
    if count == 0:
        print("   ✅ Nenhuma barra com espaço encontrada. Já está limpo!")
        return

    # Substitui a barra + espaços por apenas espaços puros, 
    # mantendo o alinhamento visual
    content = content.replace("\\  ", "   ")
    content = content.replace("\\ ", "  ")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"   🧹 Sucesso! {count} barras residuais foram removidas.")
    print("   -> Agora é só rodar o Kuro_Recompiler novamente!")

if __name__ == "__main__":
    clean_orphan_slashes()