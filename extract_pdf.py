import urllib.request
import PyPDF2
import tempfile
import sys
import re

url = "http://wl.ua/oldsite/archive/archive/WL4x_docs/Manual_programming.pdf"

print("Downloading...")
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        pdf_data = response.read()
except Exception as e:
    print(e)
    sys.exit(1)

with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
    tmp.write(pdf_data)
    tmp_path = tmp.name

out_f = open('pdf_output_utf8.txt', 'w', encoding='utf-8')

def fix_text(t):
    # Depending on how PyPDF2 extracted it, it might be cp1251 interpreted as cp1252 or cp866
    # Let's try fixing common russian mojibake
    try:
        return t.encode('cp1252', 'ignore').decode('cp1251', 'ignore')
    except:
        pass
    try:
        return t.encode('cp1251', 'ignore').decode('cp866', 'ignore')
    except:
        return t

try:
    with open(tmp_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if not page_text: continue
            
            # fix encoding maybe?
            fixed = ""
            for char in page_text:
                try:
                    c = char.encode('cp1251').decode('cp866')
                    fixed += c
                except:
                    fixed += char

            # if G43 or G17 is in the text
            if re.search(r'(G43|G17|G18|G19|\bH[0-9]{1,2}\b)', fixed, re.IGNORECASE):
                out_f.write(f"\n--- Page {i+1} ---\n")
                lines = fixed.split('\n')
                for j, line in enumerate(lines):
                    if re.search(r'(G43|G17|G18|G19|\bH[0-9]{1,2}\b|коррек|длин)', line, re.IGNORECASE):
                        start = max(0, j-2)
                        end = min(len(lines), j+3)
                        out_f.write('\n'.join(lines[start:end]) + '\n------\n')
except Exception as e:
    print(e)
finally:
    out_f.close()
