import json
with open('care_dialogs.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
incoming = []
for dialog in data:
    for msg in dialog['messages']:
        if not msg['is_outgoing'] and msg['text']:
            incoming.append(msg['text'])
keywords = {'оплата': ['оплат', 'платеж', 'деньг', 'карт', 'перевод'], 'доступ': ['доступ', 'пароль', 'логин', 'войти'], 'расписание': ['расписани', 'когда', 'время', 'дата'], 'возврат': ['возврат', 'вернуть'], 'техпроблемы': ['не работает', 'ошибка', 'не грузится'], 'благодарность': ['спасибо', 'благодар']}
print("=== Частота тем ===\n")
for topic, words in keywords.items():
    count = sum(1 for msg in incoming if any(w in msg.lower() for w in words))
    pct = round(count / len(incoming) * 100, 1)
    print(f"{topic}: {count} ({pct}%)")
print(f"\nВсего входящих: {len(incoming)}")
