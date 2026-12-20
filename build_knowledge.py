import os
import docx
import fitz
import json

docs_path = "/Users/natalia/tg-export/docs"
output = []

for filename in os.listdir(docs_path):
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
            print(f"OK: {filename} ({len(text)} символов)")
    except Exception as e:
        print(f"ОШИБКА: {filename} — {e}")

full_knowledge = "\n".join(output)

with open("/Users/natalia/tg-export/knowledge.txt", "w", encoding="utf-8") as f:
    f.write(full_knowledge)

print(f"\nГотово! База знаний: {len(full_knowledge)} символов из {len(output)} файлов")
