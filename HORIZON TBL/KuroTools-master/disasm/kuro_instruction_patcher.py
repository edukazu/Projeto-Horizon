import os
import re

def patch_instructions():
    input_file = "ED9InstructionsSet.py"
    output_file = "ED9InstructionsSet_KURO.py"
    
    print(f"🐢 [Patcher] Procurando {input_file}...")
    
    # Verifica se o arquivo existe na pasta atual
    if not os.path.exists(input_file):
        # Tenta procurar na pasta disasm/ se estivermos na raiz
        if os.path.exists(os.path.join("disasm", input_file)):
            input_file = os.path.join("disasm", input_file)
            output_file = os.path.join("disasm", output_file)
            print(f"   -> Encontrado em: {input_file}")
        else:
            print("❌ Erro: ED9InstructionsSet.py não encontrado.")
            print("   Coloque este script na mesma pasta do arquivo.")
            return

    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    print("   -> Aplicando correções para Horizon Engine (Kuro)...")
    
    # --- DEFINIÇÃO DAS NOVAS FUNÇÕES ---
    
    # Correção para Opcode 0x00 (Antigo NOP -> Novo TEXT ID)
    new_cmd_00 = """def Cmd_system_00(self, stream):
    self.name = "OP_00_TEXT"
    # KURO FIX: Consumes 4 bytes (String ID)
    self.operands.append(operand(stream, "int", 4))
"""

    # Correção para Opcode 0x04 (Antigo Call -> Novo TEXT ID)
    new_cmd_04 = """def Cmd_system_04(self, stream):
    self.name = "OP_04_TEXT"
    # KURO FIX: Consumes 4 bytes (String ID)
    self.operands.append(operand(stream, "int", 4))
"""

    # Correção para Opcode 0x40 (Geralmente Unknown -> Novo DIALOGUE)
    # Nota: O nome da função original pode variar (Cmd_system_40 ou Cmd_unknown_40)
    # Vamos forçar a criação de uma função padrão
    new_cmd_40 = """def Cmd_system_40(self, stream):
    self.name = "OP_40_DIALOGUE"
    # KURO FIX: Consumes 4 bytes (String ID)
    self.operands.append(operand(stream, "int", 4))
"""

    # --- APLICAÇÃO DOS PATCHES ---
    
    # 1. Substitui Cmd_system_00
    # Procura pela definição original usando Regex para pegar o bloco
    pattern_00 = r"def Cmd_system_00\(self, stream\):.*?(?=\ndef)"
    if re.search(pattern_00, content, re.DOTALL):
        content = re.sub(pattern_00, new_cmd_00.strip(), content, flags=re.DOTALL)
        print("   ✅ Opcode 0x00 corrigido (System -> Text ID).")
    else:
        print("   ⚠️ Aviso: Cmd_system_00 não encontrado. Adicionando ao final.")
        content += "\n\n" + new_cmd_00

    # 2. Substitui Cmd_system_04
    pattern_04 = r"def Cmd_system_04\(self, stream\):.*?(?=\ndef)"
    if re.search(pattern_04, content, re.DOTALL):
        content = re.sub(pattern_04, new_cmd_04.strip(), content, flags=re.DOTALL)
        print("   ✅ Opcode 0x04 corrigido (System -> Text ID).")
    else:
        print("   ⚠️ Aviso: Cmd_system_04 não encontrado. Adicionando ao final.")
        content += "\n\n" + new_cmd_04

    # 3. Substitui ou Cria Cmd_system_40
    # Primeiro checa se existe mapeamento no dicionário
    if "(0, 0x40)" not in content:
        print("   -> Mapeando 0x40 no dicionário...")
        # Tenta inserir no dicionário commands_dict
        content = content.replace("commands_dict= {", "commands_dict= {\n    (0, 0x40) : \"Cmd_system_40\",")
    
    # Agora substitui a função
    pattern_40 = r"def Cmd_system_40\(self, stream\):.*?(?=\ndef)"
    if re.search(pattern_40, content, re.DOTALL):
        content = re.sub(pattern_40, new_cmd_40.strip(), content, flags=re.DOTALL)
        print("   ✅ Opcode 0x40 corrigido.")
    else:
        # Tenta achar Cmd_unknown_40 se existir
        pattern_unk_40 = r"def Cmd_unknown_40\(self, stream\):.*?(?=\ndef)"
        if re.search(pattern_unk_40, content, re.DOTALL):
             content = re.sub(pattern_unk_40, new_cmd_40.strip(), content, flags=re.DOTALL)
             content = content.replace("\"Cmd_unknown_40\"", "\"Cmd_system_40\"") # Atualiza dicionário se precisar
             print("   ✅ Opcode 0x40 (Unknown) corrigido.")
        else:
             content += "\n\n" + new_cmd_40
             print("   ✅ Opcode 0x40 adicionado.")

    # --- SALVAR ---
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(content)

    print("-" * 40)
    print(f"✅ SUCESSO! Novo arquivo gerado: {output_file}")
    print("👉 Agora, renomeie 'ED9InstructionsSet_KURO.py' para 'ED9InstructionsSet.py'")
    print("   (Faça backup do original antes!)")

if __name__ == "__main__":
    patch_instructions()