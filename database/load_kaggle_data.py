import pandas as pd
import psycopg2
from datetime import datetime

# Load CSV
df = pd.read_csv("cars.csv", encoding="latin1")

# -----------------------------
# Helper Functions (VERY IMPORTANT)
# -----------------------------
def parse_int(value):
    try:
        return int(value)
    except:
        return None

def parse_date(value):
    try:
        return datetime.strptime(str(value), "%d-%m-%Y").date()
    except:
        return None

def parse_bool(value):
    if str(value).lower() in ["true", "yes"]:
        return True
    return False

# -----------------------------
# DB Connection
# -----------------------------
conn = psycopg2.connect(
    host="localhost",
    database="cars_db",
    user="postgres",
    password="postgres"
)

cursor = conn.cursor()

# -----------------------------
# Insert Data
# -----------------------------
success = 0
failed = 0

for _, row in df.iterrows():
    try:
        cursor.execute("""
            INSERT INTO cars (
                brand, model, transmission, make_year, reg_year,
                fuel_type, engine_capacity, km_driven, ownership,
                price, overall_cost, has_insurance, spare_key,
                reg_number, title
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            row['brand'],
            row['model'],
            row['transmission'],
            parse_int(row['make_year']),
            parse_date(row['reg_year']),
            row['fuel_type'],
            parse_int(row['engine_capacity(CC)']),
            parse_int(row['km_driven']),
            row['ownership'],
            parse_int(row['price']),
            parse_int(row['overall_cost']),
            parse_bool(row['has_insurance']),
            parse_bool(row['spare_key']),
            str(row['reg_number']),
            str(row['title'])
        ))

        success += 1

    except Exception as e:
        conn.rollback()   # VERY IMPORTANT
        print("Skipping row:", e)
        failed += 1

# Commit at end
conn.commit()

cursor.close()
conn.close()

print(f"✅ Loaded Successfully: {success} rows")
print(f"❌ Failed Rows: {failed}")