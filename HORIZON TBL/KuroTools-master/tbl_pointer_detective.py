import struct
import os
import argparse

def readint(f, size): return int.from_bytes(f.read(size), 'little')

def detective(filename, target_offset_hex):
    target_offset = int(target_offset_hex, 16)
    print(f"🐢 [Detetive] Procurando quem aponta para: 0x{target_offset:X}")
    
    with open(filename, "rb") as f:
        f.read(4) # TBL
        header_count = readint(f, 4)
        
        headers = []
        for _ in range(header_count):
            name = f.read(64).replace(b"\0", b"").decode("utf-8")
            _ = f.read(4) # CRC
            start = readint(f, 4)
            length = readint(f, 4)
            count = readint(f, 4)
            headers.append({"name": name, "start": start, "length": length, "count": count})

        found = False
        
        for h in headers:
            # Pula tabelas vazias
            if h["count"] == 0: continue
            
            f.seek(h["start"])
            print(f"   -> Varrendo tabela: {h['name']} (Len: {h['length']})...")
            
            # Lê a tabela inteira
            for i in range(h["count"]):
                entry_start = h["start"] + (i * h["length"])
                raw_entry = f.read(h["length"])
                
                # Varre a entrada de 8 em 8 bytes (u64)
                # Tenta achar o ponteiro
                for offset_in_entry in range(0, len(raw_entry), 8):
                    if offset_in_entry + 8 <= len(raw_entry):
                        val = int.from_bytes(raw_entry[offset_in_entry:offset_in_entry+8], 'little')
                        
                        if val == target_offset:
                            print("\n🚨🚨 ENCONTRADO! 🚨🚨")
                            print(f"   A tabela '{h['name']}' é a dona do texto!")
                            print(f"   Estrutura da Linha {i}:")
                            
                            # Mostra a estrutura sugerida
                            # Divide a entrada em QWORDS para vermos onde está o texto
                            qwords = []
                            for k in range(0, len(raw_entry), 8):
                                q = int.from_bytes(raw_entry[k:k+8], 'little')
                                marker = " <--- AQUI (TEXTO)" if q == target_offset else ""
                                qwords.append(f"Field_{k//8}: {q}{marker}")
                            
                            for line in qwords:
                                print(f"      {line}")
                                
                            print("-" * 40)
                            print(f"SUGESTÃO PARA O UNIVERSAL MANAGER:")
                            print(f"\"{h['name']}\": {{\"format\": \"<{len(qwords)}Q\", \"fields\": [REVEJA_OS_CAMPOS_ACIMA]}}")
                            found = True
                            return

        if not found:
            print("❌ Nenhum ponteiro direto encontrado para esse endereço. Pode ser um cálculo relativo ou offset diferente.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="Arquivo .tbl")
    parser.add_argument("offset", help="Offset Hex encontrado pelo Hunter (ex: 5AC8)")
    args = parser.parse_args()
    detective(args.file, args.offset)