import fitz
from ebooklib import epub
import os

def convert_pdf_to_epub(pdf_path):
    doc = fitz.open(pdf_path)
    book = epub.EpubBook()
    book.set_title(os.path.basename(pdf_path))
    book.set_language("pt")

    for i, page in enumerate(doc):
        text = page.get_text()
        chapter = epub.EpubHtml(title=f'Página {i+1}', file_name=f'pg_{i+1}.xhtml', lang='pt')
        chapter.content = f'<h1>Página {i+1}</h1><p>{text}</p>'
        book.add_item(chapter)
        book.spine.append(chapter)

    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    output_path = os.path.splitext(pdf_path)[0] + '.epub'
    epub.write_epub(output_path, book)
    print(f'PDF Convertido: {output_path}')
