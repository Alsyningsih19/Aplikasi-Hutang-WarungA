from database import Database


class HutangModel:
    def __init__(self):
        self.db = Database()
        self.init_tabel_menu()

    def init_tabel_menu(self):
        query = """
            CREATE TABLE IF NOT EXISTS daftar_menu (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama_menu TEXT NOT NULL,
                harga INTEGER NOT NULL DEFAULT 0
            )
        """
        self.db.execute_query(query)

        cek = self.db.fetch_data("SELECT COUNT(*) AS jml FROM daftar_menu")
        if cek and cek[0]["jml"] == 0:
            menu_awal = [
                ("Mie Ayam", 20000),
                ("Bakso", 25000),
                ("Bakso Urat", 18000),
                ("Bakso Beranak", 25000),
                ("Soto Makassar", 20000),
                ("Soto Ayam", 25000),
                ("Nasi Goreng Spesial", 25000),
                ("Es Teh Manis", 5000),
                ("Es Jeruk", 5000),
                ("Air Mineral", 5000),
                ("Jus Alpokat", 18000),
                ("Jus Mangga", 19000),
            ]
            for nama, harga in menu_awal:
                self.db.execute_query(
                    "INSERT INTO daftar_menu (nama_menu, harga) VALUES (?, ?)",
                    (nama, harga)
                )

    def get_semua_menu(self):
        return self.db.fetch_data("SELECT id, nama_menu, harga FROM daftar_menu ORDER BY id ASC")

    def tambah_menu(self, nama_menu, harga):
        return self.db.execute_query(
            "INSERT INTO daftar_menu (nama_menu, harga) VALUES (?, ?)",
            (nama_menu, harga)
        )

    def edit_menu(self, id_menu, nama_menu, harga):
        return self.db.execute_query(
            "UPDATE daftar_menu SET nama_menu = ?, harga = ? WHERE id = ?",
            (nama_menu, harga, id_menu)
        )

    def hapus_menu(self, id_menu):
        return self.db.execute_query(
            "DELETE FROM daftar_menu WHERE id = ?",
            (id_menu,)
        )

    def login_admin(self, username, password):
        query = "SELECT * FROM users WHERE username = ? AND password = ?"
        result = self.db.fetch_data(query, (username, password))
        return len(result) > 0

    def ganti_password(self, username_lama, username_baru, password_baru):
        if not username_lama:
            return False, "Username lama tidak boleh kosong!"
        if not username_baru:
            return False, "Username baru tidak boleh kosong!"
        if not password_baru:
            return False, "Password baru tidak boleh kosong!"

        akun = self.db.fetch_data("SELECT id FROM users WHERE username = ?", (username_lama,))
        if not akun:
            return False, "Username lama tidak ditemukan!"

        id_user = akun[0]["id"]
        bentrok = self.db.fetch_data(
            "SELECT id FROM users WHERE username = ? AND id != ?",
            (username_baru, id_user)
        )
        if bentrok:
            return False, "Username baru sudah dipakai akun lain!"

        query = "UPDATE users SET username = ?, password = ? WHERE id = ?"
        berhasil = self.db.execute_query(query, (username_baru, password_baru, id_user))
        if berhasil:
            return True, "Username dan password berhasil diperbarui!"
        return False, "Gagal memperbarui data akun di database."

    def get_semua_hutang(self):
        query = "SELECT * FROM catatan_hutang ORDER BY id ASC"
        return self.db.fetch_data(query)

    def get_hutang_by_id(self, id_hutang):
        query = "SELECT * FROM catatan_hutang WHERE id = ?"
        result = self.db.fetch_data(query, (id_hutang,))
        return result[0] if result else None

    def get_next_id(self):
        result = self.db.fetch_data("SELECT COALESCE(MAX(id), 0) AS max_id FROM catatan_hutang")
        if not result or result[0]["max_id"] is None:
            return 1
        return int(result[0]["max_id"]) + 1

    def tambah_hutang(self, nama, no_hp, keterangan, jumlah, tanggal):
        id_baru = self.get_next_id()
        query = """
            INSERT INTO catatan_hutang (id, nama_pelanggan, no_hp, keterangan_barang, jumlah_hutang, tanggal, status)
            VALUES (?, ?, ?, ?, ?, ?, 'Belum Lunas')
        """
        return self.db.execute_query(query, (id_baru, nama, no_hp, keterangan, jumlah, tanggal))

    def edit_hutang(self, id_hutang, nama, no_hp, keterangan, jumlah, status_baru):
        query = """
            UPDATE catatan_hutang
            SET nama_pelanggan = ?, no_hp = ?, keterangan_barang = ?, jumlah_hutang = ?, status = ?
            WHERE id = ?
        """
        return self.db.execute_query(query, (nama, no_hp, keterangan, jumlah, status_baru, id_hutang))

    def update_status(self, id_hutang, status_baru):
        query = "UPDATE catatan_hutang SET status = ? WHERE id = ?"
        return self.db.execute_query(query, (status_baru, id_hutang))

    def hapus_hutang(self, id_hutang):
        query = "DELETE FROM catatan_hutang WHERE id = ?"
        return self.db.execute_query(query, (id_hutang,))