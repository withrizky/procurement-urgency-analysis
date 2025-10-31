import pandas as pd
from pathlib import Path

def load_excel_data(file_path: str) -> dict:
    """Membaca seluruh sheet dari file Excel dan mengembalikannya sebagai dict of DataFrame"""
    file = Path(file_path)
    if not file.exists():
        raise FileNotFoundError(f"File {file_path} tidak ditemukan.")
    print(f"[INFO] Membaca file: {file_path}")
    sheets = pd.read_excel(file_path, sheet_name=None)
    return sheets