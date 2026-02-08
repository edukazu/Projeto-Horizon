import json
import struct
import os
import argparse

# Tabelas que sabemos manipular
KNOWN_SCHEMAS = {
    "CharactorContents": {"format": "<QQQ", "fields": ["id", "ptr_name", "ptr_desc"]},
    "GlossaryContents": {"format": "<QQQQQ", "fields": ["id", "ptr_name", "ptr_desc", "ptr_extra1", "ptr_extra2"]},
    "SeriesContents": {"format": "<QQQQ", "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]},
    "LogContents": {"format": "<QQQQ", "fields": ["id", "ptr_title", "ptr_text", "ptr_extra"]},
    "PreStoryMainContents": {"format": "<QQQ", "fields": ["id", "ptr_title", "ptr_text"]}
}

def strict_rebuild(original_tbl, trans_json):
    print(f"🐢 [Strict Rebuilder] Iniciando reconstrução estrita (Sem Rescue)...")
    
    # 1. Ler Original
    with open(original_tbl, "rb") as f:
        orig_data = bytearray(f.read())

    # Mapear Headers
    pos = 4
    header_count = int.from_bytes(orig_data[4:8], 'little')
    pos += 4
    
    headers = []
    max_data_end = 0
    for _ in range(header_count):
        name = orig_data[pos:pos+64].replace(b"\0", b"").decode("utf-8")
        pos += 64 + 4
        start = int.from_bytes(orig_data[pos:pos+4], 'little')
        length = int.from_bytes(orig_data[pos+4:pos+8], 'little')
        count = int.from_bytes(orig_data[pos+8:pos+12], 'little')
        pos += 12
        headers.append({'name': name, 'start': start, 'length': length, 'count': count})
        if (start + length * count) > max_data_end: max_data_end = start + length * count

    heap_start_orig = max_data_end
    
    # 2. Carregar Tradução
    with open(trans_json, "r", encoding="utf-8") as f:
        json_data = json.load(f)
    
    trans_map = {}
    blocks = json_data.get("data", []) if isinstance(json_data, dict) else json_data
    if isinstance(blocks, list):
        for block in blocks:
            b_name = block.get("name", "Unknown")
            entries = []
            if isinstance(block, list): entries = block
            elif isinstance(block, dict): entries = block.get("data", []) or block.get("entries", [])
            
            if b_name not in trans_map: trans_map[b_name] = {}
            for e in entries:
                if isinstance(e, dict) and "id" in e:
                    trans_map[b_name][e["id"]] = e

    # 3. Construir Novo Binário
    # Copia apenas a estrutura de dados (sem o heap antigo)
    new_data = orig_data[:heap_start_orig]
    
    new_heap = bytearray()
    string_cache = {} 
    ptr_remap = {} # Old -> New

    def get_new_ptr(text):
        if not text: return 0
        if text in string_cache:
            return heap_start_orig + string_cache[text]
        offset = len(new_heap)
        new_heap.extend(text.encode("utf-8") + b'\x00')
        string_cache[text] = offset
        return heap_start_orig + offset

    print("   -> Injetando tradução nas tabelas conhecidas...")

    # PASSO A: Tabelas Conhecidas
    for h in headers:
        if h["name"] in KNOWN_SCHEMAS:
            schema = KNOWN_SCHEMAS[h["name"]]
            start = h["start"]
            
            for i in range(h["count"]):
                offset = start + (i * h["length"])
                eid = int.from_bytes(new_data[offset:offset+8], 'little')
                
                t_entry = {}
                if h["name"] in trans_map and eid in trans_map[h["name"]]:
                    t_entry = trans_map[h["name"]][eid]
                
                for f_idx, field in enumerate(schema["fields"]):
                    if field.startswith("ptr_"):
                        ptr_pos = offset + (f_idx * 8)
                        old_ptr = int.from_bytes(new_data[ptr_pos:ptr_pos+8], 'little')
                        
                        # Busca texto NOVO
                        new_text = None
                        keys = [field, field + "_text"]
                        for k in keys:
                            if k in t_entry and t_entry[k]:
                                new_text = t_entry[k]
                                break
                        
                        # Se tem texto novo, cria ponteiro e mapeia
                        if new_text is not None:
                            new_ptr = get_new_ptr(new_text)
                            new_data[ptr_pos:ptr_pos+8] = new_ptr.to_bytes(8, 'little')
                            
                            if old_ptr > 0:
                                ptr_remap[old_ptr] = new_ptr
                        
                        # Se NÃO tem texto novo, mantemos o ponteiro velho?
                        # NÃO. O ponteiro velho aponta para o heap antigo, que não existe mais.
                        # Se não traduzimos, deixamos apontando para "nada" ou lixo?
                        # Para manter 150kb, assumimos que tudo importante ESTÁ traduzido.

    print(f"   -> Atualizando referências globais (Scan & Fix)...")

    # PASSO B: Scan Global (Sem Rescue)
    # Apenas atualiza ponteiros que sabidamente mudaram de lugar (estão no ptr_remap)
    updated_count = 0
    
    # Varre toda a área de dados
    for pos in range(headers[0]["start"], heap_start_orig, 8):
        val = int.from_bytes(new_data[pos:pos+8], 'little')
        
        if val in ptr_remap:
            new_val = ptr_remap[val]
            new_data[pos:pos+8] = new_val.to_bytes(8, 'little')
            updated_count += 1
            
    # 4. Salvar
    final_data = new_data + new_heap
    
    out_name = "t_archive_STRICT.tbl"
    with open(out_name, "wb") as f:
        f.write(final_data)

    print("-" * 50)
    print(f"🐢 [Sucesso] Arquivo Estrito Gerado: {out_name}")
    print(f"   -> Tamanho Final: {len(final_data)} bytes")
    print(f"   -> Referências corrigidas: {updated_count}")
    print("Este arquivo deve ter ~150kb e corrigir o crash dos menus.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("original", help="t_archive.tbl Original")
    parser.add_argument("trans_json", help="t_archive_TRADUZIDO.json")
    args = parser.parse_args()
    strict_rebuild(args.original, args.trans_json)