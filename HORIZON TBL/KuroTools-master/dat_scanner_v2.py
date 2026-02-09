import struct
import os
import argparse

def readint(f, size): return int.from_bytes(f.read(size), 'little')

def read_string(f):
    """Lê string estilo Falcom (Null Terminated)"""
    chars = b""
    while True:
        c = f.read(1)
        if c == b'\x00' or c == b'': break
        chars += c
    return chars.decode("utf-8", errors="ignore")

def scan_dat_v2(filename):
    print(f"🐢 [DAT Scanner V2] Analisando: {filename}")
    
    with open(filename, "rb") as f:
        # Header
        magic = f.read(4)
        version = readint(f, 4)
        
        if version < 0x18:
            print("❌ Este script é para a engine nova (0x18+).")
            return

        print(f"   -> Versão: 0x{version:X} (Horizon Engine)")
        
        # Estrutura 64-bit Correta
        func_count = readint(f, 4)
        unk_val = readint(f, 4)
        padding = f.read(8) # <--- O PULO DO GATO (8 bytes ignorados antes)
        
        table_start = f.tell()
        print(f"   -> Funções: {func_count}")
        print(f"   -> Tabela começa em: 0x{table_start:X}")
        
        # Ler Tabela de Funções
        functions = []
        for i in range(func_count):
            # Em 64-bit, o offset da função é um int32 relativo ou absoluto?
            # No Kuro, é geralmente um offset de 32-bit a partir do inicio do arquivo
            offset = readint(f, 4)
            functions.append(offset)
        
        # Validar offsets
        valid_offsets = [x for x in functions if x > table_start and x < os.path.getsize(filename)]
        print(f"   -> Offsets válidos detectados: {len(valid_offsets)}/{func_count}")
        
        if len(valid_offsets) > 0:
            first_func = valid_offsets[0]
            print(f"   -> Primeira Função em: 0x{first_func:X}")
            
            # Análise de Texto (Heurística)
            print("\n🐢 [Caça ao Tesouro: Texto]")
            # Vamos varrer o arquivo procurando strings comuns de diálogo
            # Falcom usa códigos de cor como #1C, #2C, etc, ou tags < >
            
            f.seek(first_func)
            data = f.read() # Lê do código para frente
            
            hits = 0
            offset = 0
            while offset < len(data):
                # Procura por byte que parece início de texto (ex: ASCII legível)
                # Mas vamos focar em achar sequências nulas
                end = data.find(b'\x00', offset)
                if end == -1: break
                
                chunk = data[offset:end]
                if len(chunk) > 3:
                    try:
                        text = chunk.decode("utf-8")
                        # Filtro básico: Tem cara de diálogo?
                        if "T" in text or "#" in text or "<" in text or len(text) > 5:
                            # Verifica se é só lixo binário
                            if sum(1 for c in text if c.isalnum() or c in " .,?!'<>()#") > len(text) * 0.7:
                                print(f"   📍 Texto encontrado (Offset Relativo +{offset}): \"{text[:40]}...\"")
                                hits += 1
                                if hits >= 5: break # Mostra só 5 exemplos
                    except:
                        pass
                
                offset = end + 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="Arquivo .dat")
    args = parser.parse_args()
    scan_dat_v2(args.file)