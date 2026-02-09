import struct
import os
import argparse

def readint(f, size): return int.from_bytes(f.read(size), 'little')

def scan_dat(filename):
    print(f"🐢 [DAT Scanner] Analisando: {filename}")
    
    with open(filename, "rb") as f:
        # 1. Validação do Magic
        magic = f.read(4)
        if magic != b"#scp":
            print(f"❌ Erro: Magic inválido ({magic}). Esperado: #scp")
            return

        # 2. Versão e Arquitetura
        version = readint(f, 4)
        print(f"   -> Versão do Script: 0x{version:X}")
        
        is_64bit = False
        if version >= 0x18: # Kuro/Horizon geralmente é 0x18+
            is_64bit = True
            print("   -> Arquitetura: 64-bit (Horizon Engine)")
        else:
            print("   -> Arquitetura: 32-bit (Legacy Engine)")

        # 3. Leitura do Cabeçalho
        if is_64bit:
            func_count = readint(f, 4)
            unk1 = readint(f, 4) # Padding ou Unknown
            table_offset = readint(f, 4) # Onde começam as funções
            # Kuro tem headers de 32 bits mesmo em modo 64? Vamos verificar.
        else:
            func_count = readint(f, 4)
            table_offset = 0x10 # Padrão antigo

        print(f"   -> Quantidade de Funções: {func_count}")
        print(f"   -> Tabela de Ponteiros em: 0x{table_offset:X}")

        # 4. Tentar ler os primeiros endereços de função
        f.seek(table_offset)
        print("\n   [Amostra de Funções]")
        
        for i in range(min(5, func_count)):
            if is_64bit:
                # Em 64-bit, ponteiros costumam ser 8 bytes OU offsets de 4 bytes.
                # No Kuro, o header da função geralmente aponta para o código.
                func_offset = readint(f, 4) # Offset relativo ou absoluto?
            else:
                func_offset = readint(f, 4)
            
            print(f"      Func[{i}]: Offset 0x{func_offset:X}")
            
            # Vamos tentar espiar o que tem nesse offset (início da função)
            save_pos = f.tell()
            f.seek(func_offset)
            first_byte = f.read(1)
            f.seek(save_pos)
            
            if first_byte:
                print(f"         -> Byte inicial: 0x{first_byte.hex().upper()}")

        print("-" * 50)
        print("Se virmos offsets válidos acima, podemos construir o Extrator Inteligente.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="Arquivo .dat")
    args = parser.parse_args()
    scan_dat(args.file)