import struct
import os
import shutil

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

def patch_binary_precision():
    orig_file = "t_quest_original.tbl"
    mod_file = "t_quest.tbl"
    txt_file = "dump_quest.txt"
    
    print(f"🐢 [Binary Patcher v3] Iniciando modo PRECISÃO CIRÚRGICA...")
    
    if not os.path.exists(orig_file):
        print("❌ Erro: t_quest_original.tbl não encontrado.")
        return
    
    # Sempre começa do zero copiando o original
    shutil.copyfile(orig_file, mod_file)
    
    if not os.path.exists(txt_file):
        print("⚠️ dump_quest.txt não encontrado.")
        return

    # 1. Carregar Traduções (Com preservação RIGOROSA de espaços)
    translations = {}
    with open(txt_file, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f):
            if "|||" in line:
                key, text = line.split("|||", 1)
                
                # CORREÇÃO V3: Não usar strip() completo!
                # Removemos apenas a quebra de linha do arquivo TXT (\n ou \r\n)
                # Mantemos espaços no início ou fim da frase do jogo.
                clean_text = text.rstrip('\n').rstrip('\r')
                
                # Reverte a tag de nova linha
                final_text = clean_text.replace("\\n", "\n")
                
                translations[key.strip()] = final_text

    # 2. Abre o arquivo para Patch
    with open(mod_file, "r+b") as f:
        f.seek(4)
        count = readint(f)
        headers = {}
        for _ in range(count):
            name = f.read(64).replace(b"\x00", b"").decode("utf-8")
            _ = f.read(4)
            start = readint(f)
            length = readint(f)
            entries = readint(f)
            headers[name] = {"start": start, "length": length, "count": entries}

        f.seek(0, 2)
        
        # Alinhamento inicial (Padding)
        pos = f.tell()
        pad = (4 - (pos % 4)) % 4
        if pad > 0: f.write(b'\x00' * pad)
        
        heap_start = f.tell()
        print(f"   Área de patch começa em: 0x{heap_start:X}")
        
        updates = 0
        skips = 0
        debug_mismatches = 0
        
        for key, new_text in translations.items():
            parts = key.split("|")
            if len(parts) != 3: continue
            
            table_name, row, col = parts[0], int(parts[1]), int(parts[2])
            
            if table_name not in headers: continue
            h = headers[table_name]
            
            ptr_offset = h["start"] + (row * h["length"]) + (col * 8)
            f.seek(ptr_offset)
            current_ptr = struct.unpack("<Q", f.read(8))[0]
            
            # --- COMPARAÇÃO RIGOROSA ---
            original_text = ""
            if current_ptr > 0:
                original_text = read_string_at(f, current_ptr)
            
            if original_text == new_text:
                skips += 1
                continue
            
            # DEBUG: Mostra os primeiros 5 erros para entendermos o que está acontecendo
            if debug_mismatches < 5:
                print(f"⚠️ DIFERENÇA DETECTADA ({key}):")
                print(f"   TBL (Hex): {original_text.encode('utf-8').hex()}")
                print(f"   TXT (Hex): {new_text.encode('utf-8').hex()}")
                print(f"   Visual: '{original_text}' vs '{new_text}'")
                debug_mismatches += 1

            # --- ESCREVE O NOVO TEXTO ---
            f.seek(0, 2)
            pos = f.tell()
            pad = (4 - (pos % 4)) % 4
            if pad > 0: f.write(b'\x00' * pad)
            
            new_ptr_addr = f.tell()
            f.write(new_text.encode("utf-8") + b'\x00')
            
            f.seek(ptr_offset)
            f.write(struct.pack("<Q", new_ptr_addr))
            updates += 1

    print("-" * 50)
    print(f"✅ RELATÓRIO V3:")
    print(f"   Mantidos originais (Idênticos): {skips}")
    print(f"   Atualizados (Diferentes):       {updates}")
    
    if updates > 0:
        print("   ⚠️ ATENÇÃO: Se você não editou o TXT, 'Atualizados' deveria ser 0.")
        print("      Verifique os logs de diferença acima.")
    else:
        print("   🏆 SUCESSO ABSOLUTO: Teste Null passou (0 alterações).")

if __name__ == "__main__":
    patch_binary_precision()