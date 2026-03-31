import sys
import re
import os
sys.path.append('.')
from gcode_converter import GCodeConverter

class DummyRoot:
    def title(self, *a): pass
    def geometry(self, *a): pass
    def resizable(self, *a): pass

class DummyApp(GCodeConverter):
    def setup_ui(self): pass

app = DummyApp(DummyRoot())

with open('test.gcode', 'r') as f:
    for line in f:
        line = line.strip()
        comment = ""
        code = line
        if '(' in line:
            idx = line.find('(')
            code = line[:idx]
            comment = line[idx:]
        
        pattern = re.compile(r'([A-Za-z])(\s*)([-+]?(?:\d+\.?\d*|\.\d+))')
        new_code = pattern.sub(lambda m: app.process_line(m, 'X'), code)
        print(f"Old: {line}")
        print(f"New: {new_code + comment}\n")
