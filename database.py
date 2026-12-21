import os
import sqlite3
import sys


class Database:
    def __init__(self, db_name="warung.db"):
        self.db_path = self._resolve_db_path(db_name)
        self._init_tables()

    def _resolve_db_path(self, db_name):
        if getattr(sys, "frozen", False):
            base_dir = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
            app_dir = os.path.join(base_dir, "HutangWarung")
        else:
            app_dir = os.path.dirname(os.path.abspath(__file__))

        os.makedirs(app_dir, exist_ok=True)
        return os.path.join(app_dir, db_name)

    def connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_tables(self):
        conn = self.connect()
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS catatan_hutang (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nama_pelanggan TEXT NOT NULL,
                    no_hp TEXT DEFAULT '',
                    keterangan_barang TEXT DEFAULT '',
                    jumlah_hutang INTEGER NOT NULL DEFAULT 0,
                    tanggal TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Belum Lunas'
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS daftar_menu (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nama_menu TEXT NOT NULL,
                    harga INTEGER NOT NULL DEFAULT 0
                )
                """
            )

            cursor.execute("SELECT COUNT(*) AS jml FROM users")
            row = cursor.fetchone()
            if row and row["jml"] == 0:
                cursor.execute(
                    "INSERT INTO users (username, password) VALUES (?, ?)",
                    ("admin", "admin123"),
                )

            conn.commit()
        finally:
            conn.close()

    def fetch_data(self, query, params=()):
        conn = self.connect()
        try:
            cursor = conn.cursor()
            cursor.execute(query.replace("%s", "?"), params)
            rows = cursor.fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as err:
            print(f"SQLite fetch error: {err}")
            return []
        finally:
            conn.close()

    def execute_query(self, query, params=()):
        conn = self.connect()
        try:
            cursor = conn.cursor()
            cursor.execute(query.replace("%s", "?"), params)
            conn.commit()
            return True
        except sqlite3.Error as err:
            print(f"SQLite execute error: {err}")
            return False
        finally:
            conn.close()