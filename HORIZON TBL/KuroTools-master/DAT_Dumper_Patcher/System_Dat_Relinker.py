import struct
import os
import shutil
import json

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

def relink_system_dat():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    json_file = "system.py.json"
    
    print(f"🐢 [System Relinker] Iniciando modo Híbrido (JSON -> Binário)...")
    
    if not os.path.exists(orig_file):
        print(f"❌ {orig_file} não encontrado.")
        return
    
    if not os.path.exists(json_file):
        print(f"❌ {json_file} não encontrado. Preciso dele para saber o que traduzir.")
        return

    # 1. Carregar o JSON (Mapa do Tesouro)
    print("   Carregando traduções do JSON...")
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # Criar dicionário: Texto Original -> Texto Traduzido
    translations_map = {}
    for entry in data:
        orig = entry.get("original", "")
        trans = entry.get("translation", "")
        if orig and trans and orig != trans:
            translations_map[orig] = trans

    print(f"   -> {len(translations_map)} frases para traduzir.")

    # 2. Preparar arquivo modificado
    shutil.copyfile(orig_file, mod_file)
    
    with open(mod_file, "r+b") as f:
        content = f.read()
        f_size = len(content)
        
        # Preparar Append no final
        f.seek(0, 2)
        pos = f.tell()
        pad = (4 - (pos % 4)) % 4
        if pad > 0: f.write(b'\x00' * pad)
        
        updates = 0
        errors = 0
        
        print("   Iniciando varredura e linkagem...")
        
        for orig_text, new_text in translations_map.items():
            # Converter texto original para bytes (UTF-8)
            orig_bytes = orig_text.encode("utf-8")
            
            # Achar ONDE esse texto está no arquivo
            # Nota: Adicionamos \x00 para garantir que é a string exata e não uma substring
            text_offset = content.find(orig_bytes + b'\x00')
            
            if text_offset == -1:
                # Tenta sem o null no final, caso esteja colado em algo
                text_offset = content.find(orig_bytes)
            
            if text_offset == -1:
                # print(f"⚠️ Texto original não encontrado no binário: '{orig_text[:20]}...'")
                errors += 1
                continue
                
            # Achar QUEM aponta para esse offset (O Ponteiro)
            # O ponteiro é o endereço (text_offset) escrito em 4 bytes little endian
            ptr_bytes = struct.pack("<I", text_offset)
            
            # Procurar o ponteiro no arquivo inteiro
            ptr_location = content.find(ptr_bytes)
            
            if ptr_location == -1:
                # print(f"⚠️ Ponteiro não encontrado para: '{orig_text[:20]}...' (Offset: {text_offset})")
                errors += 1
                continue
                
            # ACHAMOS TUDO! Hora da cirurgia.
            
            # 1. Escrever tradução no final
            f.seek(0, 2) # Fim do arquivo
            pos = f.tell()
            pad = (4 - (pos % 4)) % 4
            if pad > 0: f.write(b'\x00' * pad)
            
            new_addr = f.tell()
            f.write(new_text.encode("utf-8") + b'\x00')
            
            # 2. Atualizar todos os ponteiros que apontavam para o antigo
            # Pode haver mais de um lugar apontando para o mesmo texto
            search_start = 0
            replaced_count = 0
            
            while True:
                idx = content.find(ptr_bytes, search_start)
                if idx == -1: break
                
                f.seek(idx)
                f.write(struct.pack("<I", new_addr))
                
                search_start = idx + 4
                replaced_count += 1
            
            updates += 1

    print("-" * 50)
    print(f"✅ Concluído!")
    print(f"   Frases atualizadas: {updates}")
    print(f"   Frases não encontradas/sem ponteiro: {errors}")
    print(f"   Arquivo Gerado: {mod_file}")
    
    if updates == 0:
        print("🚨 AVISO CRÍTICO: Nenhuma frase foi atualizada.")
        print("   Isso significa que o formato dos ponteiros do system.dat é diferente do padrão.")

if __name__ == "__main__":
    relink_system_dat()