import csv
import json
import os

CSV_FIELDS = ["name", "category", "price", "billing_cycle", "due_date", "is_free_trial"]


def export_to_json(subscriptions, filepath):
    """[Konsep DDP 1: File Handling (Write JSON)]"""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, mode="w", encoding="utf-8") as file:
        json.dump(subscriptions, file, indent=2, ensure_ascii=False)
    return filepath


def import_from_json(filepath):
    """[Konsep DDP 1: File Handling (Read JSON) & Exception Handling]"""
    try:
        with open(filepath, mode="r", encoding="utf-8") as file:
            data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Format JSON harus berupa list of objects.")
            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"File tidak ditemukan: {filepath}")
    except json.JSONDecodeError as e:
        raise ValueError(f"File JSON rusak atau tidak valid: {e}")


def export_to_csv(subscriptions, filepath):
    """[Konsep DDP 1: File Handling (Write CSV) & Dictionary Filtering]"""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for sub in subscriptions:
            filtered_row = {key: sub.get(key) for key in CSV_FIELDS}
            writer.writerow(filtered_row)
    return filepath


def import_from_csv(filepath):
    """[Konsep DDP 1: File Handling (Read CSV) & Type Casting]"""
    imported_items = []
    try:
        with open(filepath, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row_num, row in enumerate(reader, start=2):
                try:
                    imported_items.append({
                        "name": row["name"].strip(),
                        "category": row["category"].strip(),
                        "price": int(float(row["price"])),
                        "billing_cycle": row["billing_cycle"].strip().lower(),
                        "due_date": row["due_date"].strip(),
                        "is_free_trial": row["is_free_trial"].strip().lower() in ("true", "1", "yes"),
                    })
                except (KeyError, ValueError) as e:
                    raise ValueError(f"Data tidak valid pada baris ke-{row_num}: {e}")
        return imported_items
    except FileNotFoundError:
        raise FileNotFoundError(f"File CSV tidak ditemukan: {filepath}")