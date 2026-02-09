import os

def list_files(startpath):
    output = []
    for root, dirs, files in os.walk(startpath):
        level = root.replace(startpath, '').count(os.sep)
        indent = ' ' * 4 * (level)
        output.append(f'{indent}{os.path.basename(root)}/')
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            output.append(f'{subindent}{f}')
    return "\n".join(output)

target_path = r"G:\Projeto CS1\Projeto-Horizon\HORIZON TBL\KuroTools-master"
output_file = os.path.join(target_path, "structure.txt")

if __name__ == "__main__":
    if not os.path.exists(target_path):
        print(f"Diretório não encontrado: {target_path}")
    else:
        structure = list_files(target_path)
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(structure)
        print(f"Estrutura salva em: {output_file}")