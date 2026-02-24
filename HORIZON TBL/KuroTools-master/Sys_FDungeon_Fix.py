import os

def fix_assembler_bug():
    filename = "sys_fdungeon_MOD.py"
    
    print(f"🐢 [Assembler Fix] Corrigindo bug de indexação negativa em: {filename}")
    
    if not os.path.exists(filename):
        return print(f"❌ {filename} não encontrado.")

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    bug_line = 'AssignVar("VAR_-1", INT(0))'
    safe_line = 'AssignVar("VAR_0", INT(0))'

    if bug_line in content:
        content = content.replace(bug_line, safe_line)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print("   ✅ Bug curado! 'VAR_-1' foi substituída por 'VAR_0' com sucesso.")
        print("   -> Tente rodar o Kuro_Recompiler.py novamente!")
    else:
        print("   ✅ Nenhum 'VAR_-1' encontrado. O script já está corrigido.")

if __name__ == "__main__":
    fix_assembler_bug()