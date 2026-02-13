import struct
import os
import re

def readint(f): return int.from_bytes(f.read(4), 'little')

def is_valid_text(b_bytes):
    try:
        # Filtros para evitar lixo de memória
        if len(b_bytes) < 2: return False
        text = b_bytes.decode("utf-8")
        
        # Ignora nomes de arquivos, funções internas, etc.
        if text.isidentifier(): return False 
        if re.match(r'^[a-zA-Z0-9_]+$', text): return False
        
        # Aceita se tiver caracteres comuns de diálogo ou japonês
        # Ajuste conforme necessidade
        return True
    except:
        return False

def dump_dat_blind():
    filename = "system.dat"
    output_txt = "dump_system.txt"
    
    print(f"🐢 [Blind Dat Dumper] Farejando textos em: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado.")
        return

    with open(filename, "rb") as f:
        data = f.read()

    file_size = len(data)
    strings_found = []
    
    # 1. Encontrar todas as strings terminadas em Null (0x00)
    # Regex para capturar sequências de bytes imprimíveis utf-8
    # Isso é uma aproximação. Vamos varrer o arquivo.
    
    print("   -> Escaneando strings...")
    current_string_bytes = bytearray()
    start_offset = 0
    
    for i in range(file_size):
        byte = data[i]
        
        if byte != 0:
            if len(current_string_bytes) == 0:
                start_offset = i
            current_string_bytes.append(byte)
        else:
            # Fim da string (Null)
            if len(current_string_bytes) > 0:
                if is_valid_text(current_string_bytes):
                    # 2. VERIFICAÇÃO DE REFERÊNCIA (Vital!)
                    # Só nos importam strings que têm um ponteiro apontando para elas
                    # Procuramos o offset (start_offset) dentro do arquivo
                    pointer_pattern = struct.pack("<I", start_offset)
                    
                    # Se encontrarmos esse padrão no arquivo, é uma string usada!
                    if data.find(pointer_pattern) != -1:
                        text = current_string_bytes.decode("utf-8", "ignore")
                        clean_text = text.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")
                        strings_found.append(f"{start_offset}|||{clean_text}")
            
            current_string_bytes = bytearray()

    print(f"   -> Encontradas {len(strings_found)} strings referenciadas.")
    
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(strings_found))
        
    print(f"✅ Dump concluído: {output_txt}")
    print("   Formato: OFFSET|||TEXTO")

if __name__ == "__main__":
    dump_dat_blind()