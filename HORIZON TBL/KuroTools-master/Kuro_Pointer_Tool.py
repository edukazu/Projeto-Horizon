import json
import os
import shutil
import argparse
import struct
import re

# Endereço Base Virtual do Kuro (Descobrimos ser 0xC0000000)
VIRTUAL_BASE = 0xC0000000

def readint(f): return int.from_bytes(f.read(4), 'little')

def extract(dat_file):
    print(f"🐢 [Kuro Pointer Tool] Extraindo: {dat_file}")
    
    with open(dat_file, "rb") as f:
        data = f.read()

    # 1. Varre o código procurando ponteiros virtuais (0xC000XXXX)
    pointers = {} # Map: Offset_Texto -> [Lista de locais no código que apontam pra ele]
    
    # Header termina em 0x18. Strings começam lá pro final.
    # Vamos varrer o arquivo inteiro procurando padrões C0 00 XX XX
    # Mas cuidado: 0xC000XXXX - 0xC0000000 = Offset Real
    
    print("   -> Mapeando ponteiros no código...")
    
    # Varre de 4 em 4 bytes (alinhado)
    for i in range(0, len(data) - 4, 1): # Scan byte-a-byte para garantir (algumas instruções não alinham)
        val = struct.unpack_from("<I", data, i)[0]
        
        # Verifica se é um ponteiro virtual válido
        if (val & 0xFFFF0000) == VIRTUAL_BASE:
            real_offset = val - VIRTUAL_BASE
            
            # O offset aponta para dentro do arquivo?
            if 0 < real_offset < len(data):
                # O que tem nesse offset? É uma string?
                # Verifica se é imprimível
                try:
                    end = data.find(b'\x00', real_offset)
                    if end != -1 and (end - real_offset) > 1:
                        # Extrai a string candidata
                        s_bytes = data[real_offset:end]
                        text = s_bytes.decode('utf-8')
                        
                        # Filtro básico de qualidade (evita lixo de memória)
                        if any(c.isalnum() for c in text) or '#' in text:
                            if real_offset not in pointers:
                                pointers[real_offset] = []
                            pointers[real_offset].append(i) # Salva onde o ponteiro está
                except:
                    pass

    print(f"   -> Encontrados {len(pointers)} textos referenciados por ponteiros.")

    # 2. Gera o JSON
    entries = []
    # Ordena por offset do texto para ficar organizado
    for txt_offset in sorted(pointers.keys()):
        # Re-lê o texto para garantir
        end = data.find(b'\x00', txt_offset)
        text = data[txt_offset:end].decode('utf-8')
        
        # Referências (onde no código esse texto é chamado)
        refs = pointers[txt_offset]
        
        entries.append({
            "offset": txt_offset, # Onde o texto está HOJE
            "pointers": refs,     # Onde devemos atualizar o ponteiro AMANHÃ
            "original": text,
            "translation": text
        })

    out_json = dat_file + ".json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)
        
    print(f"✅ Extração Concluída: {out_json}")

def insert(dat_file):
    json_file = dat_file + ".json"
    if not os.path.exists(json_file):
        # Fallback
        json_file = dat_file.replace(".dat", ".dat.json")
    
    print(f"🐢 [Kuro Pointer Tool] Reconstruindo: {dat_file}")
    
    if not os.path.exists(json_file):
        return print("❌ JSON não encontrado.")

    # Carrega original e JSON
    with open(dat_file, "rb") as f:
        original_data = bytearray(f.read())
        
    with open(json_file, "r", encoding="utf-8") as f:
        entries = json.load(f)

    # ESTRATÉGIA DE RECONSTRUÇÃO:
    # 1. Mantemos o arquivo original até o início das strings (preserva código e header).
    # 2. Cortamos as strings antigas (lixo).
    # 3. Criamos um NOVO bloco de strings no final.
    # 4. Atualizamos os ponteiros no código para o novo endereço.

    # Para saber onde cortar, vamos achar o menor offset de texto usado
    min_text_offset = len(original_data)
    for entry in entries:
        if entry["offset"] < min_text_offset:
            min_text_offset = entry["offset"]
            
    print(f"   -> Área de Texto Original começava em: 0x{min_text_offset:X}")
    print("   -> Cortando e recriando Strings...")
    
    # Cria o novo binário (Dados até o corte)
    # ATENÇÃO: Cortar pode ser perigoso se houver dados misturados. 
    # MODO SEGURO: Não cortar. Apenas adicionar no final (Append).
    # O arquivo vai crescer, mas é 100% seguro. O lixo antigo fica lá, inútil.
    
    new_data = original_data[:] # Copia tudo
    
    # Onde vamos começar a escrever as novas strings? No final atual.
    current_write_cursor = len(new_data)
    
    updated_count = 0
    
    for entry in entries:
        trans_txt = entry.get("translation", entry["original"])
        
        # Converte para bytes
        txt_bytes = trans_txt.encode("utf-8") + b'\x00'
        
        # O novo endereço desse texto será o final do arquivo atual
        new_offset = current_write_cursor
        
        # Escreve o texto no final do arquivo (Append)
        new_data.extend(txt_bytes)
        
        # Atualiza o cursor
        current_write_cursor += len(txt_bytes)
        
        # Agora a mágica: Atualizar os ponteiros no código!
        # Calcula o novo Ponteiro Virtual
        new_virtual_ptr = VIRTUAL_BASE + new_offset
        ptr_bytes = struct.pack("<I", new_virtual_ptr)
        
        # Vai em cada lugar que chamava esse texto e atualiza
        for ptr_loc in entry["pointers"]:
            # Escreve os 4 bytes do novo ponteiro na posição da instrução
            new_data[ptr_loc : ptr_loc+4] = ptr_bytes
            
        updated_count += 1

    # Salva
    out_name = dat_file.replace(".dat", "_MOD.dat")
    with open(out_name, "wb") as f:
        f.write(new_data)

    print("-" * 50)
    print(f"✅ Arquivo Infinito Gerado: {out_name}")
    print(f"   -> Textos realocados: {updated_count}")
    print(f"   -> Tamanho Novo: {len(new_data)} bytes (Original: {len(original_data)})")
    print("   -> NENHUM LIMITE DE CARACTERES! 🎉")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["extract", "insert"], help="Modo")
    parser.add_argument("file", help="Arquivo .dat")
    args = parser.parse_args()
    
    if args.mode == "extract":
        extract(args.file)
    else:
        insert(args.file)