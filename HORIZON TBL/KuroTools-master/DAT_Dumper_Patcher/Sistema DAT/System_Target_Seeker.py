import os

def seek_targets():
    filename = "system.dat"
    targets = ["Viewed", "Purchased", "Not Purchased"] # Adicionei 'Not Purchased' por precaução
    
    print(f"🐢 [System Seeker] Procurando alvos em: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado.")
        return

    with open(filename, "rb") as f:
        data = f.read()

    for t in targets:
        # Codifica para bytes (ASCII/UTF-8)
        b_target = t.encode("utf-8")
        count = 0
        start = 0
        
        print(f"\n🔍 Procurando por: '{t}' (Hex: {b_target.hex().upper()})")
        
        while True:
            offset = data.find(b_target, start)
            if offset == -1:
                break
            
            # Contexto de segurança: mostra o que tem em volta
            context = data[offset:offset+len(b_target)+5] 
            print(f"   ✅ Encontrado em Offset: 0x{offset:X} | Contexto: {context}")
            
            count += 1
            start = offset + 1
            
        if count == 0:
            print("   ❌ Não encontrado.")

if __name__ == "__main__":
    seek_targets()