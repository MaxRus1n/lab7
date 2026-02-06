import sys
from datetime import date, datetime
import pandas as pd
import matplotlib.pyplot as plt

csv_file = "employees.csv"

def calc_age(birthdate_str):
    b = datetime.strptime(birthdate_str, "%Y-%m-%d").date()
    today = date.today()
    return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

try:
    df = pd.read_csv(csv_file, sep=";")
    print("Ok")
except FileNotFoundError:
    print("Помилка: CSV файл не знайдено.")
    sys.exit(1)
except Exception as e:
    print(f"Помилка при відкритті CSV: {e}")
    sys.exit(1)

df["age"] = df["birthdate"].apply(calc_age)

def age_category(age):
    if age < 18:
        return "younger_18"
    elif age <= 45:
        return "18-45"
    elif age <= 70:
        return "45-70"
    else:
        return "older_70"

df["age_cat"] = df["age"].apply(age_category)

# 1. Стать
gender_counts = df["gender"].value_counts()
print("\nКількість за статтю:")
print(gender_counts)

gender_counts.plot(kind="bar", title="Кількість співробітників за статтю")
plt.xlabel("Стать")
plt.ylabel("Кількість")
plt.tight_layout()
plt.savefig("gender_chart.png")
plt.show()

# 2. Вікові категорії
age_cat_counts = df["age_cat"].value_counts()
print("\nКількість за віковими категоріями:")
print(age_cat_counts)

age_cat_counts.plot(kind="bar", title="Кількість співробітників за віковими категоріями")
plt.xlabel("Категорія")
plt.ylabel("Кількість")
plt.tight_layout()
plt.savefig("age_chart.png")
plt.show()

# 3. Стать у кожній категорії
grouped = df.groupby(["age_cat", "gender"]).size().unstack(fill_value=0)
print("\nСтать у кожній віковій категорії:")
print(grouped)

grouped.plot(kind="bar", stacked=True, title="Стать у кожній віковій категорії")
plt.xlabel("Категорія")
plt.ylabel("Кількість")
plt.tight_layout()
plt.savefig("gender_age_chart.png")
plt.show()