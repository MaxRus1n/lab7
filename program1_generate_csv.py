import csv
import random
from datetime import date
from faker import Faker

fake = Faker("uk_UA")

# 20+ жіночих по батькові
female_patr = [
    "Іванівна", "Петрівна", "Олексіївна", "Ігорівна", "Миколаївна",
    "Сергіївна", "Андріївна", "Юріївна", "Володимирівна", "Богданівна",
    "Олегівна", "Романівна", "Василівна", "Геннадіївна", "Степанівна",
    "Григорівна", "Федорівна", "Арсенівна", "Тарасівна", "Ярославівна"
]

# 20+ чоловічих по батькові
male_patr = [
    "Іванович", "Петрович", "Олексійович", "Ігорович", "Миколайович",
    "Сергійович", "Андрійович", "Юрійович", "Володимирович", "Богданович",
    "Олегович", "Романович", "Васильович", "Геннадійович", "Степанович",
    "Григорович", "Федорович", "Арсенович", "Тарасович", "Ярославович"
]
def random_birthdate():
    year = random.randint(1938, 2008)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return date(year, month, day)

filename = "employees.csv"

total = 500
female_count = int(total * 0.4)
male_count = total - female_count

records = []

# Чоловіки (60%)
for _ in range(male_count):
    last_name = fake.last_name_male()
    first_name = fake.first_name_male()
    patronymic = random.choice(male_patr)
    job = fake.job()
    city = fake.city()
    birthdate = random_birthdate()

    records.append([
        "M",
        last_name,
        first_name,
        patronymic,
        job,
        city,
        birthdate.isoformat()
    ])

# Жінки (40%)
for _ in range(female_count):
    last_name = fake.last_name_female()
    first_name = fake.first_name_female()
    patronymic = random.choice(female_patr)
    job = fake.job()
    city = fake.city()
    birthdate = random_birthdate()

    records.append([
        "F",
        last_name,
        first_name,
        patronymic,
        job,
        city,
        birthdate.isoformat()
    ])

# Перемішуємо записи
random.shuffle(records)

# Запис у CSV
with open(filename, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "gender", "last_name", "first_name", "patronymic",
        "job", "city", "birthdate"
    ])
    writer.writerows(records)

print(f"CSV файл '{filename}' створено. Записів: {len(records)}")