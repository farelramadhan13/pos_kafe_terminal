# Sistem Point of Sale Kafe Berbasis Terminal

Aplikasi kasir kafe berbasis terminal (CLI) menggunakan Python 3.
Proyek akhir mata kuliah **Algoritma dan Pemrograman**.

## Fitur

1. **Login kasir** — username + PIN, maksimal 3 percobaan (PIN tersamar `*`).
2. **Manajemen menu (CRUD)** — tambah, lihat, ubah, hapus item dengan
   nama, kategori (kopi / non-kopi / makanan / camilan), harga, dan stok.
3. **Transaksi** — pilih item dan jumlah, cek stok, bangun keranjang,
   pilih dine-in (dengan nomor meja) atau takeaway.
4. **Diskon otomatis** — 5% jika subtotal di atas Rp 100.000.
5. **Pajak / service charge** — 10% dihitung setelah diskon.
6. **Struk** — nama kafe, tanggal/jam, daftar item, subtotal, diskon,
   pajak, total, pembayaran, kembalian.
7. **Riwayat transaksi** — tersimpan dan bisa dilihat.
8. **Data persisten** — disimpan di JSON (`data/menu.json`, `data/riwayat.json`).
9. **Validasi input** — program tidak crash pada input yang salah.

## Struktur Proyek

```
pos_terminal/
├── main.py          # alur program dan menu utama
├── auth.py          # login kasir
├── menu.py          # CRUD menu
├── transaksi.py     # keranjang, total, diskon, pajak
├── struk.py         # cetak struk + riwayat transaksi
├── storage.py       # baca/tulis JSON
├── validasi.py      # helper validasi input
├── ui.py            # banner, menu, tabel, output berwarna
├── requirements.txt # daftar library
└── data/
    ├── menu.json      # data menu
    └── riwayat.json   # riwayat transaksi
```

## Modularisasi

- **Logika bisnis** (`menu.py`, `transaksi.py`, `storage.py`, `validasi.py`)
  tidak bergantung pada library UI.
- **Tampilan** (`ui.py`, `struk.py`) menggunakan `rich`, `questionary`,
  `pyfiglet`, dan `pwinput`.

## Instalasi

```bash
# klon repository
git clone <url-repository-anda>
cd pos_kafe_terminal

# buat environment virtual
python3 -m venv .venv

# aktifkan (Linux / macOS)
source .venv/bin/activate
# aktifkan (Windows)
.venv\Scripts\activate

# install library
pip install -r requirements.txt
```

## Cara Menjalankan

```bash
python3 main.py
```

## Login Default

| Username | PIN  |
|----------|------|
| `admin`  | `1234` |

Ubah nilai `USERNAME` dan `PIN` di bagian atas `auth.py`.

## Cara Pakai

1. Jalankan program, login dengan akun kasir.
2. Pilih **1. Kelola Menu** untuk menambah item sebelum transaksi pertama.
3. Pilih **2. Transaksi Baru**:
   - pilih jenis pesanan (dine-in / takeaway),
   - masukkan ID menu dan jumlah (0 = selesai),
   - bayar sesuai total,
   - struk tampil dan transaksi tersimpan.
4. Pilih **3. Riwayat Transaksi** untuk melihat transaksi sebelumnya.

## Aturan Bisnis

- Diskon **5%** berlaku jika subtotal **di atas Rp 100.000**.
- Pajak/service charge **10%** dihitung dari subtotal **setelah** diskon.
- Nilai di atas dapat diubah di konstanta `transaksi.py`
  (`AMBANG_DISKON`, `PERSEN_DISKON`, `PERSEN_PAJAK`).

## Teknologi

- Python 3
- [rich](https://pypi.org/project/rich/) — tabel, panel, warna
- [questionary](https://pypi.org/project/questionary/) — menu pilihan panah
- [pyfiglet](https://pypi.org/project/pyfiglet/) — banner ASCII art
- [pwinput](https://pypi.org/project/pwinput/) — input PIN tersamar
- [colorama](https://pypi.org/project/colorama/) — dukungan warna di Windows
  
# pos_kafe_terminal
pos(point of sale)/kasir kafe berbasis terminal
