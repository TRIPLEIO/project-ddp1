from datetime import date, timedelta
from database.db import init_db, get_all_subscriptions, add_subscription


def _date_offset(days):
    """Menghasilkan string tanggal YYYY-MM-DD dengan selisih hari dari hari ini."""
    return (date.today() + timedelta(days=days)).isoformat()


def seed_demo_data():
    """
    [Konsep DDP 1: List of Dictionaries & Perulangan (For Loop)]
    Mengisi database dengan data contoh realistis jika tabel masih kosong.
    """
    init_db()

    if get_all_subscriptions():
        print("Database sudah berisi data. Seeding dilewati.")
        return

    sample_data = [
        {"name": "Spotify Premium Student", "category": "Entertainment", "price": 27500, "billing_cycle": "monthly", "due_date": _date_offset(2), "is_free_trial": False},
        {"name": "Gemini Pro", "category": "Productivity", "price": 309000, "billing_cycle": "monthly", "due_date": _date_offset(1), "is_free_trial": True},
        {"name": "YouTube Premium", "category": "Entertainment", "price": 69000, "billing_cycle": "monthly", "due_date": _date_offset(5), "is_free_trial": False},
        {"name": "Netflix Basic", "category": "Entertainment", "price": 65000, "billing_cycle": "monthly", "due_date": _date_offset(16), "is_free_trial": False},
        {"name": "Canva Pro", "category": "Design", "price": 769000, "billing_cycle": "yearly", "due_date": _date_offset(45), "is_free_trial": False},
        {"name": "iCloud+ 50GB", "category": "Cloud", "price": 15000, "billing_cycle": "monthly", "due_date": _date_offset(-2), "is_free_trial": False},
    ]

    for item in sample_data:
        add_subscription(item)

    print(f"Berhasil mengisi {len(sample_data)} data langganan demo ke SQLite.")


if __name__ == "__main__":
    seed_demo_data()