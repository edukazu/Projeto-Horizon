import sys
import os
import traceback

# Importa o motor do Assembler da RAÍZ
try:
    from ED9Assembler import *
except ImportError:
    print("❌ Erro Crítico: Não encontrei 'ED9Assembler.py' na raiz.")
    sys.exit(1)

def main():
    print("🐢 [Kuro Recompiler v2] Iniciando sistema...")

    if len(sys.argv) < 2:
        print("❌ Uso: python Kuro_Recompiler.py ARQUIVO.py")
        return

    script_file = sys.argv[1]
    
    if not os.path.exists(script_file):
        print(f"❌ Arquivo não encontrado: {script_file}")
        return

    print(f"   -> Lendo script: {script_file}")
    
    try:
        with open(script_file, "r", encoding="utf-8") as f:
            script_content = f.read()
            
        # --- AUTO-FIX DE IMPORTAÇÃO ---
        # O script gerado procura em 'disasm.ED9Assembler', mas nós estamos na raiz.
        # Vamos corrigir isso dinamicamente na memória.
        if "from disasm.ED9Assembler import *" in script_content:
            print("   🔧 Corrigindo caminho de importação (disasm. -> root)...")
            script_content = script_content.replace("from disasm.ED9Assembler import *", "from ED9Assembler import *")
            
    except Exception as e:
        print(f"❌ Erro ao ler arquivo: {e}")
        return

    print("   -> Executando reconstrução...")
    
    try:
        # Executa o conteúdo corrigido
        exec(script_content, globals())
        
        # Compila
        print("   -> Compilando binário final (.dat)...")
        compile() 
        
        print(f"\n✅ SUCESSO ABSOLUTO! 🐢🎉")
        print(f"   Arquivo .dat gerado com sucesso!")
        
    except Exception as e:
        print(f"\n💥 ERRO DURANTE A EXECUÇÃO:")
        traceback.print_exc()

if __name__ == "__main__":
    main()