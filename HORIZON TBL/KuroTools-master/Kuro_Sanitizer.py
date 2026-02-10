import os

def sanitize_manager():
    target = "Kuro_Python_Manager_v2.py"
    
    if not os.path.exists(target):
        print("❌ Arquivo não encontrado.")
        return

    print(f"🧹 Limpando emojis de: {target}")
    
    with open(target, "r", encoding="utf-8") as f:
        content = f.read()

    # Substitui a Tartaruga por texto seguro
    # \U0001f422 é o código da 🐢
    new_content = content.replace("\U0001f422", "[Kuro]")
    
    # Substitui outros emojis comuns de check/erro
    new_content = new_content.replace("✅", "[OK]")
    new_content = new_content.replace("❌", "[ERRO]")
    new_content = new_content.replace("⚠️", "[AVISO]")
    new_content = new_content.replace("🐢", "[Kuro]") 
    
    with open(target, "w", encoding="utf-8") as f:
        f.write(new_content)
        
    print("✨ Arquivo limpo! O Windows não vai mais reclamar.")

if __name__ == "__main__":
    sanitize_manager()