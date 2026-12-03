import os
import json
from datetime import datetime
import requests
import pandas as pd

# --- ЗАДАНИЕ 1. Первый GET-запрос ---
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print("Статус-код:", response.status_code)

# --- ЗАДАНИЕ 2. Разбор ответа: имена пользователей ---
data = response.json()
print("Всего пользователей:", len(data))

for user in data:
    print(user["name"], "-", user["email"])

print("Город первого пользователя:", data[0]["address"]["city"])

# --- ЗАДАНИЕ 3. Данные API в DataFrame ---
df = pd.DataFrame(data)
df = df[["id", "name", "username", "email", "phone", "website"]]
print("\nТаблица пользователей:")
print(df.head())

# --- ЗАДАНИЕ 4. Сохранение датасета в CSV и JSON ---
os.makedirs("data", exist_ok=True)

df.to_csv("data/users.csv", index=False)

with open("data/users.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\nФайлы сохранены:", os.listdir("data"))

# --- ЗАДАНИЕ 5. Грязные данные: пропуски и дубликаты ---
dirty = [dict(u) for u in data]  # копии словарей
dirty[0]["email"] = None         # пропуск
dirty.append(dirty[1])           # дубликат

df_dirty = pd.DataFrame(dirty)
df_dirty = df_dirty[["id", "name", "email"]]

print("\nПропуски по колонкам:")
print(df_dirty.isnull().sum())
print("Найдено дубликатов:", df_dirty.duplicated().sum())

# --- ЗАДАНИЕ 6. Функция бэкапа данных с датой в имени ---
def fetch_and_backup(api_url, prefix="users", folder="data"):
    """Делает GET-запрос и сохраняет ответ с датой в имени файла."""
    resp = requests.get(api_url)
    if resp.status_code != 200:
        print("Запрос не удался, код:", resp.status_code)
        return None

    json_data = resp.json()
    stamp = datetime.now().strftime("%Y-%m-%d")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{prefix}_{stamp}.json")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)

    print("Бэкап сохранён:", path)
    return pd.DataFrame(json_data)

print("\nСоздание бэкапов:")
df_users_backup = fetch_and_backup("https://jsonplaceholder.typicode.com/users", prefix="users")
df_todos_backup = fetch_and_backup("https://jsonplaceholder.typicode.com/todos", prefix="todos")
