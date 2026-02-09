import json
import os

# Caminhos dos arquivos
tbl_path = r'g:\Projeto CS1\Projeto-Horizon\HORIZON TBL\KuroTools-master\t_archive.tbl.json'
traduzido_path = r'g:\Projeto CS1\Projeto-Horizon\HORIZON TBL\KuroTools-master\t_archive.tbl_TRADUZIDO.json'

def main():
    print(f"Lendo arquivo traduzido: {traduzido_path}")
    with open(traduzido_path, 'r', encoding='utf-8') as f:
        traduzido_data = json.load(f)

    # Criar um mapa de ID -> Texto para TimeLineList
    timeline_map = {}
    for block in traduzido_data['data']:
        if block['name'] == 'TimeLineList':
            for entry in block['entries']:
                if 'ptr_event_desc_text' in entry:
                    timeline_map[entry['id']] = entry['ptr_event_desc_text']
            break
    
    if not timeline_map:
        print("Erro: Estrutura TimeLineList não encontrada ou vazia no arquivo traduzido.")
        return

    print(f"Lendo arquivo original: {tbl_path}")
    with open(tbl_path, 'r', encoding='utf-8') as f:
        tbl_data = json.load(f)

    updated_count = 0
    for block in tbl_data['data']:
        if block['name'] == 'TimeLineList':
            for entry in block['entries']:
                entry_id = entry['id']
                if entry_id in timeline_map:
                    entry['ptr_event_desc_text'] = timeline_map[entry_id]
                    updated_count += 1
            break

    print(f"Salvando alterações em: {tbl_path}")
    with open(tbl_path, 'w', encoding='utf-8') as f:
        json.dump(tbl_data, f, indent=2, ensure_ascii=False)

    print(f"Concluído! {updated_count} entradas de TimeLineList foram atualizadas.")

if __name__ == "__main__":
    main()