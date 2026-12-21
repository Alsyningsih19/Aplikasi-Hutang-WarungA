import csv
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk
from model import HutangModel


class AplikasiHutangWarung:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pencatatan Hutang Warung - Pro Version")
        self.root.geometry("1060x680")
        self.model = HutangModel()

        self.bg_color = "#f4f6f9"
        self.primary_color = "#2c3e50"
        self.root.configure(bg=self.bg_color)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="black",
            rowheight=32,
            fieldbackground="white",
            borderwidth=1,
            relief="solid"
        )

        style.configure(
            "Treeview.Heading",
            background="#2980b9",
            foreground="white",
            font=("Arial", 10, "bold"),
            relief="solid"
        )
        style.map("Treeview.Heading", background=[("active", "#3498db")])

        self.halaman_login()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ==================== HALAMAN LOGIN ====================
    def halaman_login(self):
        self.clear_window()
        self.pw_terlihat = False

        frame = tk.Frame(self.root, bg="white", padx=32, pady=32, relief="raised", bd=1)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="LOGIN ADMIN", font=("Arial", 16, "bold"), bg="white", fg=self.primary_color).pack(pady=(0, 20))

        tk.Label(frame, text="Username:", font=("Arial", 11), bg="white").pack(anchor="w")
        self.entry_user = tk.Entry(frame, font=("Arial", 11), width=28, relief="solid", bd=1)
        self.entry_user.pack(pady=(5, 15), ipady=4)

        tk.Label(frame, text="Password:", font=("Arial", 11), bg="white").pack(anchor="w")

        pw_box = tk.Frame(frame, bg="white", relief="solid", bd=1)
        pw_box.pack(pady=(5, 4), fill="x")

        self.entry_pass = tk.Entry(
            pw_box,
            font=("Arial", 11),
            width=23,
            show="*",
            relief="flat",
            bd=0,
            highlightthickness=0
        )
        self.entry_pass.pack(side="left", fill="x", expand=True, padx=(6, 0), ipady=4)

        self.btn_mata_pw = tk.Button(
            pw_box,
            text="👁",
            font=("Arial", 10),
            bg="white",
            fg="#475569",
            activebackground="#f1f5f9",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.toggle_lihat_password
        )
        self.btn_mata_pw.pack(side="right", padx=(2, 4))

        lbl_ganti_pw = tk.Label(
            frame,
            text="Ganti Password",
            font=("Arial", 9, "underline"),
            bg="white",
            fg="#2980b9",
            cursor="hand2"
        )
        lbl_ganti_pw.pack(anchor="w", pady=(2, 16))
        lbl_ganti_pw.bind("<Button-1>", lambda e: self.buka_ganti_password())

        tk.Button(
            frame,
            text="Login",
            font=("Arial", 11, "bold"),
            bg="#2980b9",
            fg="white",
            width=20,
            cursor="hand2",
            command=self.proses_login
        ).pack(ipady=6)

    def toggle_lihat_password(self):
        self.pw_terlihat = not self.pw_terlihat
        if self.pw_terlihat:
            self.entry_pass.config(show="")
            self.btn_mata_pw.config(text="🙈", fg="#2980b9")
        else:
            self.entry_pass.config(show="*")
            self.btn_mata_pw.config(text="👁", fg="#475569")

    def proses_login(self):
        user = self.entry_user.get()
        pwd = self.entry_pass.get()

        if self.model.login_admin(user, pwd):
            self.halaman_utama()
        else:
            messagebox.showerror("Error", "Username atau Password salah!")

    # ==================== GANTI USERNAME & PASSWORD ====================
    def buka_ganti_password(self):
        win = tk.Toplevel(self.root)
        win.title("Ganti Username & Password")
        win.geometry("380x295")
        win.configure(bg="#f4f6f9")
        win.grab_set()

        tk.Label(win, text="GANTI USERNAME & PASSWORD", font=("Arial", 13, "bold"), bg="#f4f6f9", fg=self.primary_color).pack(pady=(15, 10))

        tk.Label(win, text="Username Lama:", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_user_lama = tk.Entry(win, font=("Arial", 10), width=30, relief="solid", bd=1)
        e_user_lama.pack(pady=(2, 8), ipady=3)

        tk.Label(win, text="Username Baru:", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_user_baru = tk.Entry(win, font=("Arial", 10), width=30, relief="solid", bd=1)
        e_user_baru.pack(pady=(2, 8), ipady=3)

        tk.Label(win, text="Password Baru (bebas berapa digit/huruf):", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_baru = tk.Entry(win, font=("Arial", 10), width=30, show="*", relief="solid", bd=1)
        e_baru.pack(pady=(2, 12), ipady=3)

        def proses_simpan():
            u_lama = e_user_lama.get().strip()
            u_baru = e_user_baru.get().strip()
            p_baru = e_baru.get()
            ok, pesan = self.model.ganti_password(u_lama, u_baru, p_baru)
            if ok:
                win.destroy()
            else:
                messagebox.showerror("Error", pesan, parent=win)

        tk.Button(
            win,
            text="Simpan Perubahan",
            bg="#2980b9",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=proses_simpan
        ).pack(pady=5, ipady=4, ipadx=10)

    # ==================== HALAMAN UTAMA (DASHBOARD) ====================
    def halaman_utama(self):
        self.clear_window()

        header = tk.Frame(self.root, bg=self.primary_color, height=64)
        header.pack(fill="x")

        header_kiri = tk.Frame(header, bg=self.primary_color)
        header_kiri.pack(side="left", padx=22, pady=12)

        tk.Label(
            header_kiri,
            text="DASHBOARD - HUTANG PIUTANG WARUNG",
            font=("Arial", 14, "bold"),
            bg=self.primary_color,
            fg="white"
        ).pack(side="left")

        tk.Label(
            header_kiri,
            text="• Pencatatan Hutang & Kas Harian",
            font=("Arial", 10),
            bg=self.primary_color,
            fg="#cbd5e1"
        ).pack(side="left", padx=(10, 0), pady=(3, 0))

        tk.Button(
            header,
            text="Logout",
            bg="#c0392b",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.halaman_login
        ).pack(side="right", padx=22, pady=14, ipadx=6)

        content = tk.Frame(self.root, bg=self.bg_color, padx=18, pady=16)
        content.pack(fill="both", expand=True)

        # Form Input Kiri
        form_frame = tk.LabelFrame(content, text=" Tambah Catatan Hutang ", font=("Arial", 11, "bold"), bg="white", padx=16, pady=16)
        form_frame.pack(side="left", fill="y", padx=(0, 18), pady=4)

        tk.Label(form_frame, text="Nama Pelanggan:", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(4, 0))
        self.e_nama = tk.Entry(form_frame, font=("Arial", 10), width=26, relief="solid", bd=1)
        self.e_nama.pack(pady=(3, 10), ipady=3)

        tk.Label(form_frame, text="No HP:", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(4, 0))
        self.e_hp = tk.Entry(form_frame, font=("Arial", 10), width=26, relief="solid", bd=1)
        self.e_hp.pack(pady=(3, 10), ipady=3)

        quick_menu_box = tk.LabelFrame(form_frame, text=" Pilih dari Daftar Menu ", font=("Arial", 9, "bold"), bg="#f8fafc", padx=10, pady=8)
        quick_menu_box.pack(fill="x", pady=(4, 10))

        self.menu_map = {}
        self.combo_menu_cepat = ttk.Combobox(quick_menu_box, state="readonly", width=22)
        self.combo_menu_cepat.pack(fill="x", pady=(0, 6), ipady=2)
        self.muat_pilihan_menu_cepat()

        baris_qty = tk.Frame(quick_menu_box, bg="#f8fafc")
        baris_qty.pack(fill="x")

        tk.Label(baris_qty, text="Qty:", bg="#f8fafc", font=("Arial", 9)).pack(side="left")
        self.e_qty = tk.Entry(baris_qty, font=("Arial", 9), width=5, relief="solid", bd=1)
        self.e_qty.insert(0, "1")
        self.e_qty.pack(side="left", padx=(6, 8), ipady=2)

        tk.Button(
            baris_qty,
            text="+ Masukkan",
            bg="#16a085",
            fg="white",
            font=("Arial", 8, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.tambah_menu_cepat_ke_form
        ).pack(side="right", ipady=3, ipadx=8)

        tk.Label(form_frame, text="Pesanan:", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(4, 0))
        self.e_ket = tk.Entry(form_frame, font=("Arial", 10), width=26, relief="solid", bd=1)
        self.e_ket.pack(pady=(3, 10), ipady=3)

        tk.Label(form_frame, text="Jumlah Hutang (Rp):", bg="white", font=("Arial", 10)).pack(anchor="w", pady=(4, 0))
        self.e_jml = tk.Entry(form_frame, font=("Arial", 10), width=26, relief="solid", bd=1)
        self.e_jml.pack(pady=(3, 14), ipady=3)

        tk.Button(
            form_frame,
            text="Simpan Hutang",
            bg="#2980b9",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=23,
            command=self.simpan_hutang
        ).pack(ipady=6, pady=(0, 8))
        tk.Button(
            form_frame,
            text="Bersihkan",
            bg="#7f8c8d",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=23,
            command=self.bersihkan_form
        ).pack(ipady=5)

        # Panel Kanan
        right_panel = tk.Frame(content, bg=self.bg_color)
        right_panel.pack(side="right", fill="both", expand=True, pady=4)

        # Tombol Aksi Utama di Bawah
        btn_frame = tk.Frame(right_panel, bg=self.bg_color)
        btn_frame.pack(fill="x", side="bottom", pady=(4, 2))

        tk.Button(
            btn_frame,
            text="Edit Data",
            bg="#f39c12",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.buka_edit_hutang
        ).pack(side="left", padx=(0, 10), ipady=4, ipadx=12)

        tk.Button(
            btn_frame,
            text="Ubah Status Jadi Lunas",
            bg="#2980b9",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.ubah_lunas
        ).pack(side="left", padx=(0, 10), ipady=4, ipadx=12)

        tk.Button(
            btn_frame,
            text="Hapus Data",
            bg="#c0392b",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.hapus_data
        ).pack(side="left", padx=(0, 10), ipady=4, ipadx=12)

        tk.Button(
            btn_frame,
            text="Export CSV",
            bg="#1f618d",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.export_csv
        ).pack(side="right", ipady=4, ipadx=12)

        # Rekap Angka di Bawah
        total_frame = tk.Frame(right_panel, bg="#ebf5fb", padx=14, pady=10, relief="solid", bd=1)
        total_frame.pack(fill="x", side="bottom", pady=(6, 6))

        self.lbl_belum_lunas = tk.Label(
            total_frame,
            text="Piutang Belum Lunas: Rp 0",
            font=("Arial", 10, "bold"),
            bg="#ebf5fb",
            fg="#c0392b"
        )
        self.lbl_belum_lunas.pack(side="left", padx=(0, 20))

        self.lbl_lunas = tk.Label(
            total_frame,
            text="Sudah Lunas: Rp 0",
            font=("Arial", 10, "bold"),
            bg="#ebf5fb",
            fg="#1e8449"
        )
        self.lbl_lunas.pack(side="left", padx=(0, 20))

        self.lbl_jumlah_catatan = tk.Label(
            total_frame,
            text="Jumlah Catatan: 0",
            font=("Arial", 10, "bold"),
            bg="#ebf5fb",
            fg="#1b4f72"
        )
        self.lbl_jumlah_catatan.pack(side="right", padx=6)

        # Filter Atas & Tombol Daftar Menu
        top_filter_frame = tk.Frame(right_panel, bg=self.bg_color)
        top_filter_frame.pack(fill="x", side="top", pady=(0, 10))

        tk.Label(top_filter_frame, text="Cari Nama:", font=("Arial", 10, "bold"), bg=self.bg_color).pack(side="left", padx=(0, 6))
        self.e_search = tk.Entry(top_filter_frame, font=("Arial", 10), width=18, relief="solid", bd=1)
        self.e_search.pack(side="left", padx=(0, 16), ipady=3)
        self.e_search.bind("<KeyRelease>", self.cari_data)

        tk.Label(top_filter_frame, text="Filter Status:", font=("Arial", 10, "bold"), bg=self.bg_color).pack(side="left", padx=(0, 6))
        self.combo_filter = ttk.Combobox(top_filter_frame, values=["Semua", "Belum Lunas", "Lunas"], state="readonly", width=12)
        self.combo_filter.pack(side="left", padx=(0, 16), ipady=2)
        self.combo_filter.set("Semua")
        self.combo_filter.bind("<<ComboboxSelected>>", self.cari_data)

        tk.Button(
            top_filter_frame,
            text="📋 Daftar Menu & Harga",
            bg="#27ae60",
            fg="white",
            font=("Arial", 9, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.buka_menu_harga
        ).pack(side="right", ipady=4, ipadx=10)

        # Tabel Data
        table_frame = tk.Frame(right_panel, bg="white", padx=2, pady=2, relief="solid", bd=1)
        table_frame.pack(fill="both", expand=True, side="top", pady=(0, 4))

        columns = ("id", "nama", "hp", "keterangan", "jumlah", "tanggal", "status")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=7)

        self.tree.heading("id", text="ID")
        self.tree.heading("nama", text="Nama Pelanggan")
        self.tree.heading("hp", text="No HP")
        self.tree.heading("keterangan", text="Pesanan")
        self.tree.heading("jumlah", text="Jumlah")
        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("status", text="Status")

        self.tree.column("id", width=35, anchor="center")
        self.tree.column("nama", width=120, anchor="w")
        self.tree.column("hp", width=105, anchor="center")
        self.tree.column("keterangan", width=150, anchor="w")
        self.tree.column("jumlah", width=100, anchor="e")
        self.tree.column("tanggal", width=95, anchor="center")
        self.tree.column("status", width=90, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(fill="both", expand=True, side="left")
        scrollbar.pack(side="right", fill="y")

        self.tree.tag_configure("evenrow", background="#ffffff")
        self.tree.tag_configure("oddrow", background="#f2f4f4")
        self.tree.tag_configure("status_lunas", foreground="#1e8449")
        self.tree.tag_configure("status_belum_lunas", foreground="#c0392b")

        self.muat_data()

    def muat_pilihan_menu_cepat(self):
        self.menu_map = {}
        pilihan = []
        for item in self.model.get_semua_menu():
            nama = item["nama_menu"]
            harga = int(item["harga"] or 0)
            self.menu_map[nama] = harga
            harga_fmt = f"Rp {harga:,}".replace(",", ".")
            pilihan.append(f"{nama} ({harga_fmt})")
        self.combo_menu_cepat["values"] = pilihan
        if pilihan:
            self.combo_menu_cepat.current(0)

    def tambah_menu_cepat_ke_form(self):
        teks_pilihan = self.combo_menu_cepat.get().strip()
        if not teks_pilihan:
            messagebox.showwarning("Peringatan", "Belum ada menu yang tersedia.")
            return

        nama_menu = teks_pilihan.rsplit(" (", 1)[0].strip()
        harga_satuan = self.menu_map.get(nama_menu, 0)

        try:
            qty = int(self.e_qty.get().strip())
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Qty harus berupa angka bulat minimal 1!")
            return

        subtotal = harga_satuan * qty
        item_teks = f"{nama_menu} x{qty}" if qty > 1 else nama_menu

        pesanan_lama = self.e_ket.get().strip()
        pesanan_baru = f"{pesanan_lama}, {item_teks}" if pesanan_lama else item_teks
        self.e_ket.delete(0, tk.END)
        self.e_ket.insert(0, pesanan_baru)

        jml_lama_teks = self.e_jml.get().strip().replace(".", "")
        try:
            jml_lama = int(jml_lama_teks) if jml_lama_teks else 0
        except ValueError:
            jml_lama = 0

        self.e_jml.delete(0, tk.END)
        self.e_jml.insert(0, str(jml_lama + subtotal))
        self.e_qty.delete(0, tk.END)
        self.e_qty.insert(0, "1")

    def bersihkan_form(self):
        self.e_nama.delete(0, tk.END)
        self.e_hp.delete(0, tk.END)
        self.e_ket.delete(0, tk.END)
        self.e_jml.delete(0, tk.END)
        self.e_qty.delete(0, tk.END)
        self.e_qty.insert(0, "1")

    def format_keterangan(self, teks):
        if not teks:
            return "-"
        bagian = [item.strip() for item in str(teks).split(",") if item.strip()]
        return "\n".join(bagian) if bagian else "-"

    def format_tanggal(self, tgl_str):
        if not tgl_str:
            return "-"
        s = str(tgl_str).strip()
        for fmt_asal in ("%d-%m-%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(s, fmt_asal).strftime("%d-%m-%Y")
            except ValueError:
                continue
        return s

    def sesuaikan_tinggi_baris(self, data_tampil):
        max_baris_ket = 1
        for item in data_tampil:
            ket_fmt = self.format_keterangan(item.get("keterangan_barang", ""))
            jumlah_baris = len(ket_fmt.split("\n"))
            if jumlah_baris > max_baris_ket:
                max_baris_ket = jumlah_baris
        style = ttk.Style()
        tinggi_baru = 32 if max_baris_ket <= 1 else (18 * max_baris_ket + 12)
        style.configure("Treeview", rowheight=tinggi_baru)

    def perbarui_rekap_angka(self, daftar_data):
        total_belum_lunas = 0
        total_lunas = 0

        for item in daftar_data:
            nominal = int(item.get("jumlah_hutang", 0) or 0)
            if item.get("status") == "Lunas":
                total_lunas += nominal
            else:
                total_belum_lunas += nominal

        belum_lunas_fmt = f"Rp {total_belum_lunas:,}".replace(",", ".")
        lunas_fmt = f"Rp {total_lunas:,}".replace(",", ".")

        self.lbl_belum_lunas.config(text=f"Piutang Belum Lunas: {belum_lunas_fmt}")
        self.lbl_lunas.config(text=f"Sudah Lunas: {lunas_fmt}")
        self.lbl_jumlah_catatan.config(text=f"Jumlah Catatan: {len(daftar_data)}")

    def ambil_data_terfilter(self):
        keyword = self.e_search.get().strip().lower()
        filter_status = self.combo_filter.get()

        data = self.model.get_semua_hutang()
        data = sorted(data, key=lambda x: x["id"])

        hasil = []
        for item in data:
            nama = str(item.get("nama_pelanggan", "")).lower()
            status = str(item.get("status", ""))
            if (keyword in nama) and (True if filter_status == "Semua" else (status == filter_status)):
                hasil.append(item)
        return hasil

    def tampilkan_ke_tabel(self, daftar_data):
        for row in self.tree.get_children():
            self.tree.delete(row)

        self.sesuaikan_tinggi_baris(daftar_data)

        for index, item in enumerate(daftar_data):
            jumlah_formatted = f"Rp {int(item['jumlah_hutang']):,}".replace(",", ".")
            ket_formatted = self.format_keterangan(item["keterangan_barang"])
            tgl_formatted = self.format_tanggal(item["tanggal"])
            status_teks = str(item["status"])
            tag_row = "evenrow" if index % 2 == 0 else "oddrow"
            tag_status = "status_lunas" if status_teks == "Lunas" else "status_belum_lunas"

            self.tree.insert(
                "",
                "end",
                values=(
                    item["id"],
                    item["nama_pelanggan"],
                    item["no_hp"],
                    ket_formatted,
                    jumlah_formatted,
                    tgl_formatted,
                    status_teks,
                ),
                tags=(tag_row, tag_status),
            )

        self.perbarui_rekap_angka(daftar_data)

    # Fungsi Pop-up Daftar Menu & Harga Dinamis
    def buka_menu_harga(self):
        jendela_menu = tk.Toplevel(self.root)
        jendela_menu.title("Kelola Daftar Menu & Harga")
        jendela_menu.geometry("500x560")
        jendela_menu.configure(bg="#f4f6f9")
        jendela_menu.grab_set()

        tk.Label(jendela_menu, text="DAFTAR MENU & HARGA (SESUAI USAHA)", font=("Arial", 13, "bold"), bg="#f4f6f9", fg="#2c3e50").pack(pady=(12, 8))

        form_menu = tk.LabelFrame(jendela_menu, text=" Tambah / Ubah Menu & Harga ", font=("Arial", 10, "bold"), bg="white", padx=12, pady=10)
        form_menu.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(form_menu, text="Nama Menu / Item:", bg="white", font=("Arial", 9)).grid(row=0, column=0, sticky="w", padx=(0, 8), pady=3)
        e_nama_menu = tk.Entry(form_menu, font=("Arial", 10), width=24, relief="solid", bd=1)
        e_nama_menu.grid(row=0, column=1, sticky="ew", pady=3, ipady=2)

        tk.Label(form_menu, text="Harga (Rp):", bg="white", font=("Arial", 9)).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=3)
        e_harga_menu = tk.Entry(form_menu, font=("Arial", 10), width=24, relief="solid", bd=1)
        e_harga_menu.grid(row=1, column=1, sticky="ew", pady=3, ipady=2)

        form_menu.columnconfigure(1, weight=1)

        btn_menu_baris = tk.Frame(form_menu, bg="white")
        btn_menu_baris.grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 0))

        selected_menu_id = {"id": None}

        def bersihkan_input_menu():
            selected_menu_id["id"] = None
            e_nama_menu.delete(0, tk.END)
            e_harga_menu.delete(0, tk.END)

        def muat_ulang_menu():
            for row in tree_menu.get_children():
                tree_menu.delete(row)
            data_menu = self.model.get_semua_menu()
            for idx, item in enumerate(data_menu):
                tag = "evenrow" if idx % 2 == 0 else "oddrow"
                harga_fmt = f"Rp {int(item['harga']):,}".replace(",", ".")
                tree_menu.insert("", "end", iid=str(item["id"]), values=(item["nama_menu"], harga_fmt), tags=(tag,))
            self.muat_pilihan_menu_cepat()

        def parse_harga(teks):
            bersih = teks.replace("Rp", "").replace("rp", "").replace(".", "").replace(" ", "").strip()
            return int(bersih)

        def tambah_item_menu():
            nama = e_nama_menu.get().strip()
            harga_teks = e_harga_menu.get().strip()
            if not nama or not harga_teks:
                messagebox.showerror("Error", "Nama menu dan harga wajib diisi!", parent=jendela_menu)
                return
            try:
                harga_int = parse_harga(harga_teks)
            except ValueError:
                messagebox.showerror("Error", "Harga harus berupa angka (contoh: 15000)!", parent=jendela_menu)
                return
            if self.model.tambah_menu(nama, harga_int):
                bersihkan_input_menu()
                muat_ulang_menu()
            else:
                messagebox.showerror("Error", "Gagal menambah menu ke database.", parent=jendela_menu)

        def ubah_item_menu():
            if not selected_menu_id["id"]:
                messagebox.showwarning("Peringatan", "Pilih salah satu menu di tabel terlebih dahulu!", parent=jendela_menu)
                return
            nama = e_nama_menu.get().strip()
            harga_teks = e_harga_menu.get().strip()
            if not nama or not harga_teks:
                messagebox.showerror("Error", "Nama menu dan harga wajib diisi!", parent=jendela_menu)
                return
            try:
                harga_int = parse_harga(harga_teks)
            except ValueError:
                messagebox.showerror("Error", "Harga harus berupa angka (contoh: 15000)!", parent=jendela_menu)
                return
            if self.model.edit_menu(selected_menu_id["id"], nama, harga_int):
                bersihkan_input_menu()
                muat_ulang_menu()
            else:
                messagebox.showerror("Error", "Gagal mengubah menu di database.", parent=jendela_menu)

        def hapus_item_menu():
            sel = tree_menu.selection()
            if not sel:
                messagebox.showwarning("Peringatan", "Pilih menu yang ingin dihapus!", parent=jendela_menu)
                return
            id_m = int(sel[0])
            if self.model.hapus_menu(id_m):
                bersihkan_input_menu()
                muat_ulang_menu()
            else:
                messagebox.showerror("Error", "Gagal menghapus menu.", parent=jendela_menu)

        def on_pilih_menu(event=None):
            sel = tree_menu.selection()
            if not sel:
                return
            id_m = int(sel[0])
            vals = tree_menu.item(sel[0], "values")
            selected_menu_id["id"] = id_m
            e_nama_menu.delete(0, tk.END)
            e_nama_menu.insert(0, vals[0])
            e_harga_menu.delete(0, tk.END)
            e_harga_menu.insert(0, vals[1].replace("Rp", "").replace(".", "").strip())

        tk.Button(btn_menu_baris, text="Tambah Menu", bg="#27ae60", fg="white", font=("Arial", 9, "bold"), relief="flat", cursor="hand2", command=tambah_item_menu).pack(side="left", padx=(0, 6), ipady=2, ipadx=8)
        tk.Button(btn_menu_baris, text="Ubah Menu", bg="#f39c12", fg="white", font=("Arial", 9, "bold"), relief="flat", cursor="hand2", command=ubah_item_menu).pack(side="left", padx=(0, 6), ipady=2, ipadx=8)
        tk.Button(btn_menu_baris, text="Hapus Menu", bg="#c0392b", fg="white", font=("Arial", 9, "bold"), relief="flat", cursor="hand2", command=hapus_item_menu).pack(side="left", padx=(0, 6), ipady=2, ipadx=8)
        tk.Button(btn_menu_baris, text="Reset", bg="#7f8c8d", fg="white", font=("Arial", 9, "bold"), relief="flat", cursor="hand2", command=bersihkan_input_menu).pack(side="left", ipady=2, ipadx=8)

        frame_tabel_menu = tk.Frame(jendela_menu, bg="white", padx=2, pady=2, relief="solid", bd=1)
        frame_tabel_menu.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        col_menu = ("menu", "harga")
        tree_menu = ttk.Treeview(frame_tabel_menu, columns=col_menu, show="headings", height=9)

        tree_menu.heading("menu", text="Nama Menu / Item")
        tree_menu.heading("harga", text="Harga (Rp)")

        tree_menu.column("menu", width=260, anchor="w")
        tree_menu.column("harga", width=130, anchor="e")

        tree_menu.tag_configure("evenrow", background="#ffffff")
        tree_menu.tag_configure("oddrow", background="#f2f4f4")
        tree_menu.bind("<<TreeviewSelect>>", on_pilih_menu)

        scroll_menu = ttk.Scrollbar(frame_tabel_menu, orient="vertical", command=tree_menu.yview)
        tree_menu.configure(yscrollcommand=scroll_menu.set)
        tree_menu.pack(fill="both", expand=True, side="left")
        scroll_menu.pack(side="right", fill="y")

        muat_ulang_menu()

        tk.Button(jendela_menu, text="Tutup", bg="#2c3e50", fg="white", font=("Arial", 10, "bold"), relief="flat", width=12, command=jendela_menu.destroy).pack(pady=(0, 12))

    def buka_edit_hutang(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin diedit terlebih dahulu!")
            return

        item_tabel = self.tree.item(selected)
        id_hutang = item_tabel["values"][0]
        data_asli = self.model.get_hutang_by_id(id_hutang)
        if not data_asli:
            messagebox.showerror("Error", "Data tidak ditemukan di database.")
            return

        win = tk.Toplevel(self.root)
        win.title("Edit Catatan Hutang")
        win.geometry("380x410")
        win.configure(bg="#f4f6f9")
        win.grab_set()

        tk.Label(win, text=f"EDIT DATA HUTANG (ID #{id_hutang})", font=("Arial", 12, "bold"), bg="#f4f6f9", fg=self.primary_color).pack(pady=(15, 10))

        tk.Label(win, text="Nama Pelanggan:", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_nama = tk.Entry(win, font=("Arial", 10), width=30, relief="solid", bd=1)
        e_nama.insert(0, data_asli.get("nama_pelanggan", ""))
        e_nama.pack(pady=(2, 8), ipady=2)

        tk.Label(win, text="No HP:", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_hp = tk.Entry(win, font=("Arial", 10), width=30, relief="solid", bd=1)
        e_hp.insert(0, data_asli.get("no_hp", ""))
        e_hp.pack(pady=(2, 8), ipady=2)

        tk.Label(win, text="Pesanan:", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_ket = tk.Entry(win, font=("Arial", 10), width=30, relief="solid", bd=1)
        e_ket.insert(0, data_asli.get("keterangan_barang", ""))
        e_ket.pack(pady=(2, 8), ipady=2)

        tk.Label(win, text="Jumlah Hutang (Rp):", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        e_jml = tk.Entry(win, font=("Arial", 10), width=30, relief="solid", bd=1)
        e_jml.insert(0, str(data_asli.get("jumlah_hutang", 0)))
        e_jml.pack(pady=(2, 8), ipady=2)

        tk.Label(win, text="Status:", bg="#f4f6f9", font=("Arial", 10)).pack(anchor="w", padx=30)
        combo_status = ttk.Combobox(win, values=["Belum Lunas", "Lunas"], state="readonly", width=27)
        combo_status.set(data_asli.get("status", "Belum Lunas"))
        combo_status.pack(pady=(2, 14), ipady=2)

        def proses_update():
            nama_baru = e_nama.get().strip()
            hp_baru = e_hp.get().strip()
            ket_baru = e_ket.get().strip()
            jml_teks = e_jml.get().strip()
            status_baru = combo_status.get()

            if not nama_baru or not jml_teks:
                messagebox.showerror("Error", "Nama dan Jumlah Hutang wajib diisi!", parent=win)
                return

            try:
                jml_baru = int(jml_teks)
            except ValueError:
                messagebox.showerror("Error", "Jumlah hutang harus berupa angka (contoh: 25000)!", parent=win)
                return

            if self.model.edit_hutang(id_hutang, nama_baru, hp_baru, ket_baru, jml_baru, status_baru):
                win.destroy()
                self.cari_data()
            else:
                messagebox.showerror("Error", "Gagal memperbarui data di database.", parent=win)

        tk.Button(
            win,
            text="Simpan Perubahan",
            bg="#2980b9",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=proses_update
        ).pack(pady=4, ipady=4, ipadx=12)

    def muat_data(self):
        data = self.model.get_semua_hutang()
        data = sorted(data, key=lambda x: x["id"])
        self.tampilkan_ke_tabel(data)

    def cari_data(self, event=None):
        filtered_data = self.ambil_data_terfilter()
        self.tampilkan_ke_tabel(filtered_data)

    def simpan_hutang(self):
        nama = self.e_nama.get().strip()
        hp = self.e_hp.get().strip()
        ket = self.e_ket.get().strip()
        jml = self.e_jml.get().strip()
        tanggal = datetime.now().strftime("%Y-%m-%d")

        if not nama or not jml:
            messagebox.showerror("Error", "Nama dan Jumlah Hutang wajib diisi!")
            return

        try:
            jml = int(jml)
        except ValueError:
            messagebox.showerror("Error", "Jumlah hutang harus berupa angka (contoh: 50000)!")
            return

        if self.model.tambah_hutang(nama, hp, ket, jml, tanggal):
            self.bersihkan_form()
            self.e_search.delete(0, tk.END)
            self.combo_filter.set("Semua")
            self.muat_data()
        else:
            messagebox.showerror("Error", "Gagal menyimpan ke database.")

    def ubah_lunas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin diubah statusnya!")
            return

        item = self.tree.item(selected)
        id_hutang = item["values"][0]

        if self.model.update_status(id_hutang, "Lunas"):
            self.cari_data()
        else:
            messagebox.showerror("Error", "Gagal mengubah status.")

    def hapus_data(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
            return

        item = self.tree.item(selected)
        id_hutang = item["values"][0]

        if self.model.hapus_hutang(id_hutang):
            self.cari_data()
        else:
            messagebox.showerror("Error", "Gagal menghapus data.")

    def export_csv(self):
        data_export = self.ambil_data_terfilter()
        if not data_export:
            messagebox.showwarning("Peringatan", "Tidak ada data yang dapat di-export!")
            return

        nama_bawaan = f"rekap_hutang_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
        path_file = filedialog.asksaveasfilename(
            title="Simpan Rekap CSV",
            initialfile=nama_bawaan,
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
        )
        if not path_file:
            return

        try:
            with open(path_file, mode="w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f, delimiter=";")
                writer.writerow(["ID", "Nama Pelanggan", "No HP", "Pesanan", "Jumlah (Rp)", "Tanggal", "Status"])
                for item in data_export:
                    pesanan_satu_baris = ", ".join(
                        [p.strip() for p in str(item.get("keterangan_barang", "")).split(",") if p.strip()]
                    )
                    writer.writerow([
                        item.get("id"),
                        item.get("nama_pelanggan"),
                        item.get("no_hp"),
                        pesanan_satu_baris,
                        int(item.get("jumlah_hutang", 0) or 0),
                        self.format_tanggal(item.get("tanggal")),
                        item.get("status"),
                    ])
            messagebox.showinfo("Sukses", f"Data berhasil di-export ke:\n{path_file}")
        except OSError as err:
            messagebox.showerror("Error", f"Gagal menyimpan file CSV:\n{err}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiHutangWarung(root)
    root.mainloop()