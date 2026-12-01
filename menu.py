# menu.py
# Menu CRUD: add, view, edit, delete menu items.

import storage
import validasi

# The four allowed categories.
KATEGORI = ["kopi", "non-kopi", "makanan", "camilan"]


def muat_menu():
    """Load the menu list from menu.json."""
    return storage.load_json("menu.json", [])


def simpan_menu(daftar):
    """Save the menu list to menu.json."""
    storage.save_json("menu.json", daftar)


def id_baru(daftar):
    """Return the next free id (highest id + 1)."""
    if not daftar:
        return 1
    return max(item["id"] for item in daftar) + 1


def cari_menu(daftar, id_menu):
    """Return the item with the given id, or None."""
    for item in daftar:
        if item["id"] == id_menu:
            return item
    return None


def tambah_menu():
    """Add a new menu item. Reads input from the user."""
    daftar = muat_menu()
    print("\n=== Tambah Menu ===")

    nama = validasi.input_non_empty("Nama: ")

    print("Kategori:")
    for i, kategori in enumerate(KATEGORI, start=1):
        print(f"  {i}. {kategori}")
    pilihan = validasi.input_choice(
        f"Pilih kategori (1-{len(KATEGORI)}): ", 1, len(KATEGORI)
    )
    kategori = KATEGORI[pilihan - 1]

    harga = validasi.input_integer("Harga (Rp): ", minimum=0)
    stok = validasi.input_integer("Stok: ", minimum=0)

    item = {
        "id": id_baru(daftar),
        "nama": nama,
        "kategori": kategori,
        "harga": harga,
        "stok": stok,
    }
    daftar.append(item)
    simpan_menu(daftar)
    print(f"Menu '{nama}' berhasil ditambahkan (ID {item['id']}).")
    return item


def ubah_menu():
    """Edit an existing menu item by id."""
    daftar = muat_menu()
    if not daftar:
        print("Menu masih kosong.")
        return

    id_menu = validasi.input_integer("ID menu yang akan diubah: ", minimum=1)
    item = cari_menu(daftar, id_menu)
    if item is None:
        print(f"Menu dengan ID {id_menu} tidak ditemukan.")
        return

    print(f"\nUbah menu: {item['nama']} (kosongkan untuk mempertahankan nilai lama)")

    nama = input(f"Nama [{item['nama']}]: ").strip()
    if nama:
        item["nama"] = nama

    print("Kategori:")
    for i, kategori in enumerate(KATEGORI, start=1):
        print(f"  {i}. {kategori}")
    kategori_baru = input(
        f"Pilih kategori (1-{len(KATEGORI)}) atau Enter untuk tetap: "
    ).strip()
    if kategori_baru:
        try:
            nomor = int(kategori_baru)
            if 1 <= nomor <= len(KATEGORI):
                item["kategori"] = KATEGORI[nomor - 1]
            else:
                print("  Nomor kategori tidak valid, kategori tidak diubah.")
        except ValueError:
            print("  Kategori tidak valid, kategori tidak diubah.")

    harga_baru = input(f"Harga [{item['harga']}]: ").strip()
    if harga_baru:
        try:
            item["harga"] = int(harga_baru)
        except ValueError:
            print("  Harga tidak valid, harga tidak diubah.")

    stok_baru = input(f"Stok [{item['stok']}]: ").strip()
    if stok_baru:
        try:
            item["stok"] = int(stok_baru)
        except ValueError:
            print("  Stok tidak valid, stok tidak diubah.")

    simpan_menu(daftar)
    print(f"Menu '{item['nama']}' berhasil diperbarui.")


def hapus_menu():
    """Delete a menu item by id, after confirmation."""
    daftar = muat_menu()
    if not daftar:
        print("Menu masih kosong.")
        return

    id_menu = validasi.input_integer("ID menu yang akan dihapus: ", minimum=1)
    item = cari_menu(daftar, id_menu)
    if item is None:
        print(f"Menu dengan ID {id_menu} tidak ditemukan.")
        return

    konfirmasi = validasi.input_yes_no(f"Hapus menu '{item['nama']}'? (y/t): ")
    if not konfirmasi:
        print("Penghapusan dibatalkan.")
        return

    daftar.remove(item)
    simpan_menu(daftar)
    print(f"Menu '{item['nama']}' berhasil dihapus.")
