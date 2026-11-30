import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "subscriptions.db")


def get_connection():
    """Membuka koneksi ke SQLite dengan row_factory agar hasil query mudah diubah ke Dictionary."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _row_to_dict(row):
    """
    [Konsep DDP 1: Fungsi Helper & Tipe Data Dictionary/Boolean]
    Mengubah objek Row SQLite menjadi dictionary Python murni sesuai kontrak JSON.
    """
    return {
        "id": row["id"],
        "name": row["name"],
        "category": row["category"],
        "price": row["price"],
        "billing_cycle": row["billing_cycle"],
        "due_date": row["due_date"],
        "is_free_trial": bool(row["is_free_trial"]),
    }


def init_db():
    """Membuat tabel subscriptions jika belum ada di database."""
    # [Konsep DDP 1: Exception Handling dengan try-except & Context Manager 'with']
    try:
        with get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS subscriptions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    price INTEGER NOT NULL,
                    billing_cycle TEXT NOT NULL CHECK(billing_cycle IN ('monthly', 'yearly')),
                    due_date TEXT NOT NULL,
                    is_free_trial INTEGER NOT NULL DEFAULT 0
                )
            """)
            conn.commit()
    except sqlite3.Error as e:
        raise RuntimeError(f"Gagal menginisialisasi database: {e}")


def get_all_subscriptions():
    """
    [Konsep DDP 1: List Comprehension]
    Mengambil seluruh data langganan sebagai List of Dictionaries.
    """
    try:
        with get_connection() as conn:
            rows = conn.execute("SELECT * FROM subscriptions ORDER BY due_date ASC").fetchall()
            return [_row_to_dict(row) for row in rows]
    except sqlite3.Error as e:
        raise RuntimeError(f"Gagal mengambil data langganan: {e}")


def get_subscription_by_id(sub_id):
    """Mengambil satu data langganan berdasarkan ID."""
    try:
        with get_connection() as conn:
            row = conn.execute("SELECT * FROM subscriptions WHERE id = ?", (sub_id,)).fetchone()
            return _row_to_dict(row) if row else None
    except sqlite3.Error as e:
        raise RuntimeError(f"Gagal mengambil detail langganan: {e}")


def add_subscription(data):
    """Menyimpan data langganan baru (dictionary) ke SQLite dan mengembalikan ID barunya."""
    try:
        with get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO subscriptions (name, category, price, billing_cycle, due_date, is_free_trial)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    data["name"],
                    data["category"],
                    int(data["price"]),
                    data["billing_cycle"],
                    data["due_date"],
                    1 if data.get("is_free_trial", False) else 0,
                ),
            )
            conn.commit()
            return cursor.lastrowid
    except (sqlite3.Error, KeyError, ValueError) as e:
        raise RuntimeError(f"Gagal menambahkan langganan: {e}")


def update_subscription(sub_id, data):
    """Memperbarui data langganan berdasarkan ID."""
    try:
        with get_connection() as conn:
            cursor = conn.execute(
                """
                UPDATE subscriptions
                SET name = ?, category = ?, price = ?, billing_cycle = ?, due_date = ?, is_free_trial = ?
                WHERE id = ?
                """,
                (
                    data["name"],
                    data["category"],
                    int(data["price"]),
                    data["billing_cycle"],
                    data["due_date"],
                    1 if data.get("is_free_trial", False) else 0,
                    sub_id,
                ),
            )
            conn.commit()
            return cursor.rowcount > 0
    except (sqlite3.Error, KeyError, ValueError) as e:
        raise RuntimeError(f"Gagal memperbarui langganan: {e}")


def delete_subscription(sub_id):
    """Menghapus data langganan berdasarkan ID."""
    try:
        with get_connection() as conn:
            cursor = conn.execute("DELETE FROM subscriptions WHERE id = ?", (sub_id,))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        raise RuntimeError(f"Gagal menghapus langganan: {e}")