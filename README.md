# Retail Sales ETL Pipeline

## Overview
Dự án xây dựng một ETL pipeline đơn giản để xử lý dữ liệu bán hàng từ file Excel và load vào database SQLite.  
Pipeline bao gồm các bước: Extract → Transform → Load, tập trung vào data cleaning và tính toán các chỉ số kinh doanh cơ bản.

## Tech Stack
- Python 3
- Pandas
- SQLAlchemy
- SQLite
- python-dotenv

## Project Structure

```bash
retail-etl-pipeline/
├── etl_pipeline.py          # Main ETL script
├── .env.example             # Mẫu config
├── .env                     # Configuration (không commit)
├── .gitignore
├── README.md
└── data/                    # Chứa file dữ liệu và database (không commit)
    ├── Online Retail.xlsx
    └── retail.db
```
## How to Run

1. Clone repository:
   ```bash
   git clone <your-repo-url>
   cd retail-etl-pipeline
   ```
2. Tạo virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   # source venv/bin/activate # Mac/Linux
   ```
3. Cài dependencies:
   ```Bash
   pip install -r requirements.txt
   ```
4. Copy file config:
   ```Bash
   copy .env.example .env
   ```
5. Chạy pipeline:
   ```Bash 
   python etl_pipeline.py
   ```
