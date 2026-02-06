import sys
from datetime import date, datetime
import pandas as pd

csv_file = "employees.csv"
xlsx_file = "employees.xlsx"

def calc_age(birthdate_str):
    b = datetime.strptime(birthdate_str, "%Y-%m-%d").date()
    today = date.today()
    return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

try:
    df = pd.read_csv(csv_file, sep=";")
except FileNotFoundError:
    print("Помилка: CSV файл не знайдено.")
    sys.exit(1)
except Exception as e:
    print(f"Помилка при відкритті CSV: {e}")
    sys.exit(1)

try:
    df["age"] = df["birthdate"].apply(calc_age)

    with pd.ExcelWriter(xlsx_file, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="all", index=False)

        df[df["age"] < 18].to_excel(writer, sheet_name="younger_18", index=False)
        df[(df["age"] >= 18) & (df["age"] <= 45)].to_excel(writer, sheet_name="18-45", index=False)
        df[(df["age"] > 45) & (df["age"] <= 70)].to_excel(writer, sheet_name="45-70", index=False)
        df[df["age"] > 70].to_excel(writer, sheet_name="older_70", index=False)

    print("Ok")
except PermissionError:
    print("Неможливо створити XLSX файл (можливо, він відкритий).")
except Exception as e:
    print(f"Помилка при створенні XLSX: {e}")