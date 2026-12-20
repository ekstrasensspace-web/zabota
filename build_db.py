import json
import chromadb
from sentence_transformers import SentenceTransformer

print("Загружаю диалоги...")
with open("/Users/natalia/tg-export/care_dialogs.json", "r", encoding="utf-8") as f:
    dialogs = json.load(f)

print("Загружаю модель...")
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

client = chromadb.PersistentClient(path="/Users/natalia/tg-export/chroma_db")

try:
    client.delete_collection("dialogs")
except:
    pass

collection = client.create_collection("dialogs")

pairs = []
for dialog in dialogs:
    messages = dialog["messages"]
    for i, msg in enumerate(messages):
        if not msg["is_outgoing"] and msg["text"] and i+1 < len(messages):
            next_msg = messages[i+1]
            if next_msg["is_outgoing"] and next_msg["text"]:
                pairs.append({
                    "question": msg["text"][:500],
                    "answer": next_msg["text"][:500]
                })

print(f"Найдено {len(pairs)} пар вопрос-ответ")
print("Загружаю в базу данных...")

batch_size = 100
for i in range(0, len(pairs), batch_size):
    batch = pairs[i:i+batch_size]
    texts = [p["question"] for p in batch]
    embeddings = model.encode(texts).tolist()
    collection.add(
        documents=[p["question"] for p in batch],
        embeddings=embeddings,
        metadatas=[{"answer": p["answer"]} for p in batch],
        ids=[str(i+j) for j in range(len(batch))]
    )
    if i % 1000 == 0:
        print(f"Обработано {i}/{len(pairs)}...")

print("Готово! База данных создана.")
