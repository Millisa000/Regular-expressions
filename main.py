import csv
import re
from pprint import pprint

# Читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

header = contacts_list[0]  # Сохраняем заголовок таблицы
contacts = contacts_list[1:]  # Рабочие данные

# 1. Распределение ФИО по нужным колонкам
for row in contacts:
    full_name_string = " ".join(row[:3]).strip()
    split_name = full_name_string.split(" ")

    # Записываем обратно в lastname, firstname, surname
    row[0] = split_name[0] if len(split_name) > 0 else ""
    row[1] = split_name[1] if len(split_name) > 1 else ""
    row[2] = split_name[2] if len(split_name) > 2 else ""


phone_pattern = re.compile(
    r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?(доб\.)?\s*(\d+)\)?)?"
)

for row in contacts:
    phone = row[5]
    if phone:
        match = phone_pattern.search(phone)
        if match:
            # Основная часть номера
            formatted_phone = f"+7({match.group(2)}){match.group(3)}-{match.group(4)}-{match.group(5)}"
            # Если есть добавочный номер
            if match.group(8):
                formatted_phone += f" доб.{match.group(8)}"
            row[5] = formatted_phone

merged_contacts = {}

for row in contacts:
    # Ключ для группировки — Фамилия, Имя
    key = (row[0], row[1])

    if key not in merged_contacts:
        merged_contacts[key] = row
    else:
        # Если запись уже есть, дополняем пустые поля данными
        existing_row = merged_contacts[key]
        for i in range(len(row)):
            if not existing_row[i] and row[i]:
                existing_row[i] = row[i]

# Собираем итоговый список с заголовком
result_contacts = [header] + list(merged_contacts.values())

pprint(result_contacts)

# Сохраняем получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(result_contacts)

