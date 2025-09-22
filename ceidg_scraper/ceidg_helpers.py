# -*- coding: utf-8 -*-

from ceidg_constants import POLISH_MONTHS as months
from datetime import date, datetime, timedelta
import os, shutil

def format_polish_date(date_obj) -> str:   
    day = date_obj.day
    month = months[date_obj.month - 1]
    year = date_obj.year
    return f"{day} {month} {year} r."

def dzisiaj() -> str:
    return format_polish_date(datetime.datetime.now())

def generate_report_path(base_dir="out", prefix="Raport", ext="pdf"):
    # Tworzy pełną ścieżkę do raportu w podfolderze z datą.
    # Przykład: out/2025-09-21/Raport.pdf
    today = date.today().isoformat()  # np. "2025-09-21"
    folder = os.path.join(base_dir, today)
    os.makedirs(folder, exist_ok=True)  # utwórz folder, jeśli nie istnieje

    filename = f"{prefix}.{ext}"
    return os.path.join(folder, filename)

def cleanup_old_reports(base_dir="out", days_to_keep=30):
    # Usuwa foldery z raportami starsze niż days_to_keep dni.
    cutoff = date.today() - timedelta(days=days_to_keep)

    for folder in os.listdir(base_dir):
        folder_path = os.path.join(base_dir, folder)
        if os.path.isdir(folder_path):
            try:
                folder_date = date.fromisoformat(folder)  # próba parsowania "YYYY-MM-DD"
                if folder_date < cutoff:
                    shutil.rmtree(folder_path)
                    print(f"Usunięto stary raport: {folder_path}")
            except ValueError:
                # Folder nie w formacie daty → ignorujemy
                pass

