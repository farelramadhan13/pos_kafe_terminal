import menu
import validasi

AMBANG_DISKON = 100000
PERSEN_DISKON = 5
PERSEN_PAJAK = 10


def hitung_subtotal(keranjang):
    total = 0
    for item in keranjang:
        total += item["harga"] * item["jumlah"]
    return total


def hitung_diskon(subtotal):
    if subtotal > AMBANG_DISKON:
        return round(subtotal * PERSEN_DISKON / 100)
    return 0


def hitung_pajak(setelah_diskon):
    return round(setelah_diskon * PERSEN_PAJAK / 100)


def hitung_total(keranjang):
    subtotal = hitung_subtotal(keranjang)
    diskon = hitung_diskon(subtotal)
    setelah_diskon = subtotal - diskon
    pajak = hitung_pajak(setelah_diskon)
    total = setelah_diskon + pajak
    return {
        "subtotal": subtotal,
        "diskon": diskon,
        "pajak": pajak,
        "total": total,
    }


def cari_di_keranjang(keranjang, id_menu):
    for item in keranjang:
        if item["id"] == id_menu:
            return item
    return None


def tambah_ke_keranjang(keranjang, daftar_menu, id_menu):
    item = menu.cari_menu(daftar_menu, id_menu)
    if item is None:
        print("Menu tidak ditemukan.")
        return

    if item["stok"] <= 0:
        print("Stok habis.")
        return

    jumlah = validasi.input_integer("Jumlah: ", minimum=1)

    sudah_ada = cari_di_keranjang(keranjang, id_menu)
    jumlah_lama = sudah_ada["jumlah"] if sudah_ada else 0
    if jumlah_lama + jumlah > item["stok"]:
        print(f"Stok tidak cukup. Sisa stok: {item['stok'] - jumlah_lama}.")
        return

    if sudah_ada:
        sudah_ada["jumlah"] += jumlah
        sudah_ada["subtotal"] = sudah_ada["harga"] * sudah_ada["jumlah"]
    else:
        keranjang.append(
            {
                "id": item["id"],
                "nama": item["nama"],
                "harga": item["harga"],
                "jumlah": jumlah,
                "subtotal": item["harga"] * jumlah,
            }
        )

    print(f"{item['nama']} x{jumlah} masuk keranjang.")


def buat_keranjang(daftar_menu):
    keranjang = []
    while True:
        id_menu = validasi.input_integer("ID menu (0 = selesai): ", minimum=0)
        if id_menu == 0:
            break
        tambah_ke_keranjang(keranjang, daftar_menu, id_menu)
    return keranjang


def kurangi_stok(daftar_menu, keranjang):
    for item in keranjang:
        item_menu = menu.cari_menu(daftar_menu, item["id"])
        if item_menu:
            item_menu["stok"] -= item["jumlah"]
    menu.simpan_menu(daftar_menu)


def pilih_jenis_pesanan():
    print("\nJenis pesanan:")
    print("  1. Makan di tempat (dine-in)")
    print("  2. Bawa pulang (takeaway)")
    pilihan = validasi.input_choice("Pilih (1-2): ", 1, 2)

    if pilihan == 1:
        nomor_meja = validasi.input_integer("Nomor meja: ", minimum=1)
        return {"jenis": "dine-in", "nomor_meja": nomor_meja}

    return {"jenis": "takeaway", "nomor_meja": None}


def input_pembayaran(total):
    while True:
        bayar = validasi.input_integer("Uang dibayar (Rp): ", minimum=0)
        if bayar >= total:
            return bayar
        print(f"Uang kurang. Total: Rp {total:,}.")


def hitung_kembalian(total, pembayaran):
    return pembayaran - total
