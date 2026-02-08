from io import BytesIO
import struct
import os

class ED9Disassembler:
    def __init__(self, markers=False, decompile=False):
        # Mantendo compatibilidade com os argumentos do dat2py
        self.markers = markers
        self.decompile = decompile
        self.is_64bit = False
        self.functions = []
        self.stream = None

    def read_u8(self):
        return struct.unpack("<B", self.stream.read(1))[0]

    def read_u32(self):
        return struct.unpack("<I", self.stream.read(4))[0]

    def read_u64(self):
        return struct.unpack("<Q", self.stream.read(8))[0]
    
    def read_ptr(self):
        if self.is_64bit:
            return self.read_u64()
        else:
            return self.read_u32()

    def parse_header(self):
        self.stream.seek(0)
        magic = self.stream.read(4)

        if magic == b"#scp":
            version = self.read_u32()
            
            # Versão 0x18 ou superior = Horizon (64-bit)
            if version >= 0x18:
                self.is_64bit = True
                self.function_count = self.read_u32()
                self.unknown_val = self.read_u32()
                self.stream.read(8) # Padding
                self.table_offset = self.stream.tell()
            else:
                # Kuro (Versões antigas)
                self.is_64bit = False
                self.function_count = self.read_u32()
                self.table_offset = self.stream.tell()
        else:
            # Legado
            self.is_64bit = False
            self.stream.seek(0)
            self.function_count = self.read_u32()
            self.table_offset = 4

    def parse_functions(self):
        self.stream.seek(self.table_offset)
        offsets = []
        
        for _ in range(self.function_count):
            offsets.append(self.read_ptr())

        for i, offset in enumerate(offsets):
            # Se offset for 0, ignoramos
            if offset == 0:
                continue
                
            name = f"Function_{i}"
            self.functions.append({
                "id": i,
                "name": name,
                "offset": offset
            })

    def parse(self, filename):
        """
        Método chamado pelo dat2py.py.
        Lê o arquivo, processa e salva o .py correspondente.
        """
        if not os.path.exists(filename):
            print(f"🚨 Arquivo não encontrado: {filename}")
            return

        with open(filename, "rb") as f:
            data = f.read()
        
        self.stream = BytesIO(data)
        
        # 1. Analisa a estrutura
        self.parse_header()
        print(f"🐢 [Horizon] Arquitetura: {'64-bit' if self.is_64bit else '32-bit'}")
        print(f"🐢 [Horizon] Funções encontradas: {len(self.functions)}")
        
        self.parse_functions()
        
        # 2. Gera o conteúdo do arquivo Python (Decompiler Dummy)
        lines = []
        lines.append(f"# Decompiled by KuroTools (Horizon Mod)")
        lines.append(f"# Source: {os.path.basename(filename)}")
        lines.append(f"# Functions: {len(self.functions)}")
        lines.append("")
        lines.append("import sys")
        lines.append("from kuro_lib import * # Placeholder")
        lines.append("")

        for func in self.functions:
            lines.append(f"def {func['name']}():")
            lines.append(f"    # Offset: 0x{func['offset']:X}")
            lines.append("    pass")
            lines.append("")

        # 3. Salva o arquivo .py
        outfile = filename.replace(".dat", ".py")
        if outfile == filename:
            outfile += ".py"
            
        with open(outfile, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
            
        print(f"🐢 [Sucesso] Script gerado: {outfile}")