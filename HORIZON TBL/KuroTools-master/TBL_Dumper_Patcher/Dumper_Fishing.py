import struct
import os

# CONFIGURAÇÃO DE PESCA 🎣
# Apenas a tabela FishInfo tem texto útil (Descrição na coluna 20)
# A coluna 1 é ID técnico (fis000...), ignoramos para não quebrar o jogo.
POINTER_MAP = {
    "FishInfo": [20] 
}

def readint(f): return int.from_bytes(f.read(4), 'little')

def read_string_at(f, offset):
    if offset == 0: return ""
    pos = f.tell()
    try:
        f.seek(offset)
        s = b""
        while True:
            c = f.read(1)
            if c == b'\x00' or c == b'': break
            s += c
        return s.decode("utf-8", "ignore")
    finally:
        f.seek(pos)

def dump_fishing():
    filename = "t_minigame_fishing.tbl"
    output_txt = "dump_fishing.txt"
    
    print(f"🐢 [Fishing Dumper] Preparando iscas em: {filename}")
    
    if not os.path.exists(filename):
        print(f"❌ {filename} não encontrado.")
        return

    extracted_lines = []
    
    with open(filename, "rb") as f:
        # Pular cabeçalho irrelevante (4 bytes)
        f.read(4)
        count_bytes = f.read(4)
        count = int.from_bytes(count_bytes, 'little')
        
        print(f"   Lendo {count} tabelas...")
        
        headers = []
        for _ in range(count):
            name_bytes = f.read(64)
            name = name_bytes.replace(b"\x00", b"").decode("utf-8")
            _ = f.read(4) # Padding
            start = readint(f)
            length = readint(f)
            entries = readint(f)
            headers.append({"name": name, "start": start, "length": length, "count": entries})

        for h in headers:
            if h["name"] not in POINTER_MAP: continue
            
            ptr_indices = POINTER_MAP[h["name"]]
            print(f"   🎣 Pescando textos em: {h['name']} ({h['count']} peixes)")
            
            f.seek(h["start"])
            
            for row in range(h["count"]):
                raw_row = f.read(h["length"])
                # Assumindo ponteiros de 64 bits (Q)
                num_qwords = h["length"] // 8
                vals = struct.unpack(f"<{num_qwords}Q", raw_row)
                
                for col in ptr_indices:
                    if col < len(vals):
                        ptr = vals[col]
                        if ptr > 0:
                            text = read_string_at(f, ptr)
                            # Limpeza para TXT (uma linha)
                            clean_text = text.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")
                            
                            # Formato: Tabela|Linha|Coluna|||Texto
                            line = f"{h['name']}|{row}|{col}|||{clean_text}"
                            extracted_lines.append(line)

    with open(output_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(extracted_lines))
        
    print(f"✅ Pescaria concluída! Arquivo gerado: {output_txt}")
    print("   -> Traduza a parte após '|||'")
    print("   -> Mantenha os códigos \\n")

if __name__ == "__main__":
    dump_fishing()