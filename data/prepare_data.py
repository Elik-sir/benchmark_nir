import json
import os

# Путь к вашему файлу с новостями
INPUT_JSON = 'news.json' 
# Папка, куда GraphRAG смотрит по умолчанию
OUTPUT_DIR = './input' 

def convert_json_to_txt():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    with open(INPUT_JSON, 'r', encoding='utf-8') as f:
        news_list = json.load(f)

    print(f"Конвертация {len(news_list)} новостей...")

    for news in news_list:
        # Формируем имя файла
        filename = f"{news['news_id']}.txt"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        # Собираем контент. Важно добавить Title и Date в текст, 
        # чтобы граф видел контекст времени и заголовков.
        content = (
            f"Title: {news['title']}\n"
            f"Date: {news['publication_date']}\n"
            f"Content:\n{news['text']}"
        )
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    print("Готово! Данные лежат в папке /input")

if __name__ == "__main__":
    convert_json_to_txt()