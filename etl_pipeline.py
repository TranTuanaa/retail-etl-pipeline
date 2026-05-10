import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# ====================== LOAD CONFIG TỪ .env ======================
load_dotenv()  # Đọc file .env

SOURCE_PATH = os.getenv("SOURCE_PATH")
DB_URL = os.getenv("DB_URL")

if not SOURCE_PATH or not DB_URL:
    raise ValueError("❌ Thiếu SOURCE_PATH hoặc DB_URL trong file .env")

print(f"📂 SOURCE_PATH: {SOURCE_PATH}")
print(f"🔌 DB_URL: {DB_URL}")

# Tạo folder data
os.makedirs("data", exist_ok=True)

# Tạo engine kết nối database
engine = create_engine(DB_URL)

# ====================== EXTRACT ======================
print("🚀 Đang Extract dữ liệu...")
df = pd.read_excel(SOURCE_PATH)
print(f"✅ Extract xong! Số dòng gốc: {df.shape[0]:,}")

# ====================== TRANSFORM ======================
print("🔧 Đang Transform (làm sạch)...")

df = df.dropna(subset=["CustomerID"])
df = df.drop_duplicates()

df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month

print(f"✅ Transform xong! Số dòng sạch: {df.shape[0]:,}")

# ====================== LOAD ======================
print("📤 Đang Load vào database...")

df.to_sql("fact_sales", engine, if_exists="replace", index=False)

print("🎉 HOÀN THÀNH ETL PIPELINE!")
print(f"   → Bảng: fact_sales")
print(f"   → Database: {DB_URL}")