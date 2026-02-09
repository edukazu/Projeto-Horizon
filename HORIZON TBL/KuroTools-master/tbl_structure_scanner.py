import struct
import os
import argparse

def readint(f, size): return int.from_bytes(f.read(size), 'little')

def read_string_at(f, offset, max_len=50):
    pos = f.tell()
    f.seek(offset)
    try:
        # Lê até achar \x00
        chars = b""
        while len(chars) < max_len:
            c = f.read(1)
            if c == b'\x00' or c == b'': break
            chars += c
        return chars.decode("utf-8", errors="ignore").replace("\n", "\\n")
    except:
        return "<erro>"
    finally:
        f.seek(pos)

def scan_tbl(filename):
    print(f"🐢 [Scanner] Analisando estrutura de: {filename}")
    
    with open(filename, "rb") as f:
        # 1. Análise do Header
        if f.read(4) != b"#TBL":
            print("❌ Não é um arquivo .tbl válido.")
            return

        header_count = readint(f, 4)
        print(f"   -> Tabelas encontradas: {header_count}")
        
        headers = []
        max_data_end = 0
        
        for i in range(header_count):
            name = f.read(64).replace(b"\0", b"").decode("utf-8")
            crc = readint(f, 4)
            start = readint(f, 4)
            length = readint(f, 4)
            count = readint(f, 4)
            
            headers.append({"name": name, "start": start, "length": length, "count": count})
            print(f"      [{i}] {name}: Start=0x{start:X}, Len={length}, Count={count}")
            
            if (start + length * count) > max_data_end:
                max_data_end = start + length * count

        print(f"   -> Início estimado do Heap (Texto): 0x{max_data_end:X}")
        file_size = os.path.getsize(filename)
        
        # 2. Análise de Amostra de Dados
        print("\n🐢 [Análise de Conteúdo]")
        
        for h in headers:
            print(f"\n   --- Tabela: {h['name']} ---")
            if h['count'] == 0:
                print("       (Vazia)")
                continue

            # Vamos ler a primeira entrada para tentar adivinhar o formato
            f.seek(h['start'])
            raw = f.read(h['length'])
            
            # Tenta interpretar como sequência de QWORDS (64-bit ints)
            # A maioria dos jogos Falcom modernos usa 64-bit
            if h['length'] % 8 == 0:
                num_qwords = h['length'] // 8
                vals = struct.unpack(f"<{num_qwords}Q", raw)
                
                print(f"       Raw Hex: {raw.hex().upper()}")
                print(f"       Interpretado como {num_qwords}x u64:")
                
                for idx, val in enumerate(vals):
                    is_ptr = (val >= max_data_end and val < file_size)
                    pointer_info = ""
                    
                    if is_ptr:
                        txt = read_string_at(f, val)
                        pointer_info = f" -> APONTA PARA: \"{txt}\""
                    
                    print(f"         [{idx}] Val: {val:<10} (0x{val:X}){pointer_info}")
            else:
                print(f"       Formato estranho (tamanho {h['length']} não divisível por 8).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="Arquivo .tbl para escanear")
    args = parser.parse_args()
    scan_tbl(args.file)