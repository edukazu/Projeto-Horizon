import struct
import os
import shutil

def patch_dat_blind():
    orig_file = "system.dat"
    mod_file = "system_MOD.dat"
    txt_file = "dump_system.txt"
    
    print(f"🐢 [Blind Dat Patcher] Iniciando cirurgia em: {orig_file}")
    
    if not os.path.exists(orig_file):
        print(f"❌ {orig_file} não encontrado.")
        return
    
    # Copia o original
    shutil.copyfile(orig_file, mod_file)
    
    if not os.path.exists(txt_file):
        print(f"⚠️ {txt_file} não encontrado.")
        return

    translations = {}
    with open(txt_file, "r", encoding="utf-8") as f:
        for line in f:
            if "|||" in line:
                parts = line.split("|||", 1)
                offset = int(parts[0])
                text = parts[1].strip()
                
                # Tratamento de quebras de linha
                clean_text = text.replace("\\n", "\n")
                translations[offset] = clean_text

    with open(mod_file, "r+b") as f:
        # Ler o arquivo inteiro para memória para buscar ponteiros
        data = f.read()
        
        # Preparar para escrever no final
        f.seek(0, 2)
        
        # Alinhamento
        pos = f.tell()
        pad = (4 - (pos % 4)) % 4
        if pad > 0: f.write(b'\x00' * pad)
        
        updates = 0
        skips = 0
        
        for old_offset, new_text in translations.items():
            # Ler string original para comparar (Smart Skip)
            try:
                # Recupera texto original do dump (mais rápido que ler do arquivo de novo)
                # Mas para segurança, vamos ler do arquivo original se necessário
                pass 
            except:
                pass

            # A lógica de Smart Skip aqui é mais difícil pois não temos o texto original fácil
            # Vamos confiar na edição do usuário. Se estiver no TXT, aplicamos.
            
            # 1. Escrever novo texto no final
            f.seek(0, 2)
            pos = f.tell()
            pad = (4 - (pos % 4)) % 4
            if pad > 0: f.write(b'\x00' * pad)
            
            new_ptr_addr = f.tell()
            f.write(new_text.encode("utf-8") + b'\x00')
            
            # 2. ATUALIZAR TODOS OS PONTEIROS
            # Procurar onde o 'old_offset' era usado e trocar por 'new_ptr_addr'
            
            old_ptr_bytes = struct.pack("<I", old_offset)
            new_ptr_bytes = struct.pack("<I", new_ptr_addr)
            
            # Usamos o método find do python na string de dados original
            # Note: 'data' é o conteúdo ORIGINAL.
            
            count_replaced = 0
            search_start = 0
            
            while True:
                idx = data.find(old_ptr_bytes, search_start)
                if idx == -1: break
                
                # Achou um ponteiro! Vai lá e troca.
                f.seek(idx)
                f.write(new_ptr_bytes)
                
                search_start = idx + 4
                count_replaced += 1
            
            if count_replaced > 0:
                updates += 1
            else:
                print(f"⚠️ Aviso: Texto no offset {old_offset} não tinha referências (Falso Positivo?).")

    print(f"✅ Concluído!")
    print(f"   Textos Redirecionados: {updates}")
    print(f"   Arquivo Gerado: {mod_file}")

if __name__ == "__main__":
    patch_dat_blind()