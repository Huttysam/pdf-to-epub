import sys
import os
from converter import convert_pdf_to_epub

def main():
    if len(sys.argv) < 2:
        pdf_paths = input("digite o path dos pdfs:\n").split(',')
        pdf_paths = [p.strip() for p in pdf_paths if p.strip()]
    else:
        pdf_paths = sys.argv[1:]

    for path in pdf_paths:
        if not os.path.isfile(path):
            print(f'arquivo nao encontrado: {path}')
            continue
        if not path.lower().endswith('.pdf'):
            print(f'arquivo nao e valido (nao e PDF): {path}')
            continue
        convert_pdf_to_epub(path)

if __name__ == "__main__":
    main()
