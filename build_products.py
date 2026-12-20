import os
import docx
import fitz

docs_path = "/Users/natalia/tg-export/docs"
product_keywords = ["карта продукта", "карта_продукта", "карта продукт"]
output = []

for filename in os.listdir(docs_path):
    if not any(k in filename.lower() for k in product_keywords):
        continue
    filepath = os.path.join(docs_path, filename)
    text = ""
    try:
        if filename.endswith(".docx"):
            doc = docx.Document(filepath)
            text = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
        elif filename.endswith(".pdf"):
            doc = fitz.open(filepath)
            text = "\n".join([page.get_text() for page in doc])
        if text.strip():
            output.append(f"=== {filename} ===\n{text}\n")
            print(f"OK: {filename}")
    except Exception as e:
        print(f"ОШИБКА: {filename} — {e}")

result = "\n".join(output)
with open("/Users/natalia/tg-export/products.txt", "w", encoding="utf-8") as f:
    f.write(result)
print(f"\nГотово! {len(result)} символов из {len(output)} карт продуктов")
