import os

def hunt_security_bug():
    filename = "system.dat"
    print(f"🐢 [System Bug Hunter] Caçando o erro 'Nível de Segurança' em: {filename}")
    
    if not os.path.exists(filename):
        return print(f"❌ {filename} não encontrado.")

    with open(filename, "rb") as f:
        data = f.read()

    # Procurar por uma parte do texto que sabemos que está lá (sem bugs)
    # "Nível de Segurança" (atenção aos acentos em UTF-8)
    anchor = "Nível de Segurança"
    anchor_bytes = anchor.encode("utf-8")
    
    offset = data.find(anchor_bytes)
    
    if offset != -1:
        print(f"\n✅ ENCONTRADO em 0x{offset:X}")
        
        # Vamos pegar o contexto:
        # Precisamos achar o início da tag <C3> (amarelo) que vem antes
        # Vamos olhar 20 bytes antes e 20 depois
        start = max(0, offset - 30)
        end = min(len(data), offset + 30)
        
        snippet = data[start:end]
        
        print("-" * 50)
        print(f"👀 O QUE O JOGO VÊ (Texto): {snippet.decode('utf-8', 'ignore')}")
        print("-" * 50)
        
        # Tentar isolar do <C3> até o </C>
        # Procura o <C3 na área capturada
        tag_start = snippet.find(b"\x3C\x43\x33") # <C3
        if tag_start != -1:
            bugged_part = snippet[tag_start:]
            # Corta até o final provável (</C> ou byte nulo)
            tag_end = bugged_part.find(b"\x3E\x00") # > seguido de 00 (fim comum)
            if tag_end == -1:
                tag_end = bugged_part.find(b"\x2F\x43\x3E") # /C>
                if tag_end != -1: tag_end += 3 # Inclui o >
            
            if tag_end != -1:
                final_hex = bugged_part[:tag_end].hex(" ").upper()
                print("👇 COPIE ESTE HEX PARA O CAMPO 'ORIGINAL' DO SEU JSON:")
                print(f"HEX: {final_hex}")
            else:
                print("⚠️ Achei o início <C3>, mas não o fim. Copie o HEX bruto abaixo:")
                print(snippet.hex(" ").upper())
        else:
             print("⚠️ Não achei a tag <C3> perto do texto. O HEX bruto é:")
             print(snippet.hex(" ").upper())
             
    else:
        print("❌ Frase 'Nível de Segurança' não encontrada. Verifique a acentuação ou encoding.")

if __name__ == "__main__":
    hunt_security_bug()