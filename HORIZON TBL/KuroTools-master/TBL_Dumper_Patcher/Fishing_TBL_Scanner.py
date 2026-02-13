import struct
import os

def scan_fishing_tbl():
    filename = "t_minigame_fishing.tbl"
    
    print(f"🐢 [Fishing Scanner] Analisando estrutura de: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado.")
        return

    with open(filename, "rb") as f:
        # Tenta ler o cabeçalho padrão Falcom
        # Geralmente 4 bytes irrelevantes + 4 bytes (Contagem de tabelas)
        f.read(4) 
        try:
            count_bytes = f.read(4)
            count = int.from_bytes(count_bytes, 'little')
        except:
            print("❌ Falha ao ler cabeçalho. O arquivo pode não ser um TBL padrão.")
            return
            
        print(f"   Encontradas {count} definições de tabelas.")
        
        headers = []
        for _ in range(count):
            # Lê nome (64 bytes), padding (4), start (4), length (4), entries (4)
            name_bytes = f.read(64)
            name = name_bytes.replace(b"\x00", b"").decode("utf-8")
            
            _ = f.read(4) # Padding
            start = int.from_bytes(f.read(4), 'little')
            length = int.from_bytes(f.read(4), 'little')
            entries = int.from_bytes(f.read(4), 'little')
            
            headers.append({"name": name, "start": start, "length": length, "count": entries})

        print("-" * 50)
        
        # Agora vamos analisar a primeira linha de cada tabela para achar ponteiros
        for h in headers:
            print(f"📂 Tabela: {h['name']}")
            print(f"   Offset Inicial: 0x{h['start']:X} | Tamanho Linha: {h['length']} bytes | Entradas: {h['count']}")
            
            if h['count'] > 0 and h['length'] > 0:
                # Ler a primeira linha para amostragem
                f.seek(h["start"])
                raw_row = f.read(h["length"])
                
                # Vamos assumir que são números de 64 bits (Q) ou 32 bits (I)
                # O padrão desses TBL costuma ser ponteiros de 8 bytes (Q)
                try:
                    num_qwords = h["length"] // 8
                    vals = struct.unpack(f"<{num_qwords}Q", raw_row)
                    
                    print(f"   🔎 Amostra da Linha 0 (Valores 64-bit):")
                    found_text = False
                    for idx, val in enumerate(vals):
                        # Se o valor for grande (offset) e apontar para algo dentro do arquivo
                        # Vamos ver se tem texto lá
                        if 0 < val < os.path.getsize(filename):
                            old_pos = f.tell()
                            f.seek(val)
                            sample_bytes = f.read(16)
                            f.seek(old_pos)
                            
                            # Verifica se parece texto (ASCII/UTF-8 legível)
                            try:
                                sample_str = sample_bytes.split(b'\x00')[0].decode('utf-8')
                                if len(sample_str) > 2:
                                    print(f"      [Col {idx}] Valor: 0x{val:X} -> Texto provável: '{sample_str}...'")
                                    found_text = True
                                else:
                                    print(f"      [Col {idx}] Valor: 0x{val:X} (Ponteiro, mas texto curto/binário)")
                            except:
                                # Não é texto
                                pass
                    
                    if not found_text:
                        print("      (Nenhum texto óbvio encontrado nesta tabela)")

                except Exception as e:
                    print(f"      Erro ao analisar linha: {e}")
            
            print("-" * 50)

if __name__ == "__main__":
    scan_fishing_tbl()