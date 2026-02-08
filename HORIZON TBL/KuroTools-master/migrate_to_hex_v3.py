import json
import os
import argparse

def init_argparse():
    parser = argparse.ArgumentParser(description="Migrador de Tradução para HexManager V2")
    parser.add_argument("old_json", help="Arquivo COM a tradução (ex: t_archive_FINAL.json)")
    parser.add_argument("new_json", help="Arquivo NOVO extraído pelo HexV2 (ex: t_archive.tbl.json)")
    return parser

def find_translated_text(old_entry, field_suffix):
    """
    Tenta encontrar o texto em vários formatos de chaves antigas.
    field_suffix: 'name', 'desc', 'title', 'text', 'extra'
    """
    # Lista de tentativas de nomes de campos antigos
    candidates = [
        f"ptr_{field_suffix}",          # Formato Padrão (ptr_name)
        f"ptr_{field_suffix}_text",     # Formato V2
        f"text{1 if field_suffix in ['name', 'title'] else 2}", # Formato Legado (text1, text2)
        f"text{3 if field_suffix == 'extra' else 0}"
    ]
    
    # Mapeamentos específicos de fallback
    if field_suffix == "desc": candidates.append("text2")
    if field_suffix == "text": candidates.append("text2")
    if field_suffix == "extra1": candidates.append("ptr_extra1")
    if field_suffix == "extra2": candidates.append("ptr_extra2")

    for key in candidates:
        if key in old_entry and isinstance(old_entry[key], str) and old_entry[key]:
            return old_entry[key]
    return None

def migrate():
    parser = init_argparse()
    args = parser.parse_args()

    print(f"🐢 [Migrador V3] Lendo tradução antiga: {args.old_json}")
    with open(args.old_json, "r", encoding="utf-8") as f:
        old_data = json.load(f)

    print(f"🐢 [Migrador V3] Lendo estrutura nova: {args.new_json}")
    with open(args.new_json, "r", encoding="utf-8") as f:
        new_data = json.load(f)

    # 1. Mapear o arquivo ANTIGO por ID
    old_map = {}
    
    # Tenta lidar com diferentes estruturas de JSON antigo
    blocks = old_data.get("data", [])
    headers = old_data.get("headers", [])
    
    for i, block in enumerate(blocks):
        # Nome da tabela
        h_name = headers[i]["name"] if i < len(headers) else f"Table_{i}"
        if isinstance(headers[i], str): h_name = headers[i]
        
        # Pega a lista de entradas
        entries = []
        if isinstance(block, list): entries = block
        elif isinstance(block, dict) and "data" in block: entries = block["data"]
        elif isinstance(block, dict) and "entries" in block: entries = block["entries"]
        
        if h_name not in old_map: old_map[h_name] = {}
        
        for entry in entries:
            # Tenta pegar ID
            eid = entry.get("id")
            # Se for estrutura 'strict' antiga
            if eid is None and "val" in entry: # Formato wrapper antigo
                # Não suportado neste migrador simples, assume formato limpo
                pass
            
            if eid is not None:
                old_map[h_name][eid] = entry

    # 2. Injetar no arquivo NOVO
    migrated_count = 0
    
    for block in new_data["data"]:
        h_name = block["name"]
        
        if h_name in old_map and block.get("type") == "struct":
            print(f"   -> Processando tabela: {h_name}...")
            
            for entry in block["entries"]:
                eid = entry.get("id")
                
                if eid in old_map[h_name]:
                    old_entry = old_map[h_name][eid]
                    
                    # Varre os campos do novo arquivo procurando onde cabe texto
                    for key in entry.keys():
                        if key.endswith("_text"):
                            # Descobre o tipo (name, desc, title, etc)
                            # Ex: ptr_name_text -> name
                            field_type = key.replace("ptr_", "").replace("_text", "")
                            
                            # Tenta achar tradução correspondente
                            trans_text = find_translated_text(old_entry, field_type)
                            
                            if trans_text:
                                entry[key] = trans_text
                                migrated_count += 1

    # 3. Salvar
    out_name = "t_archive_READY.json"
    with open(out_name, "w", encoding="utf-8") as f:
        json.dump(new_data, f, indent=2, ensure_ascii=False)

    print("-" * 50)
    print(f"🐢 [Sucesso] Migração concluída!")
    print(f"   -> Campos injetados: {migrated_count}")
    print(f"   -> Arquivo pronto: {out_name}")
    print("Agora use: python t_archive_hex_manager_v2.py insert t_archive_READY.json")

if __name__ == "__main__":
    migrate()