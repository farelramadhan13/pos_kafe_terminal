import auth
import menu
import struk
import transaksi
import ui
import validasi


def alur_transaksi(kasir):
    daftar_menu = menu.muat_menu()
    if not daftar_menu:
        ui.gagal("Menu kosong. Tambah menu dulu.")
        return

    ui.judul("Transaksi Baru")
    jenis = transaksi.pilih_jenis_pesanan()
    ui.tampilkan_menu(daftar_menu)
    keranjang = transaksi.buat_keranjang(daftar_menu)

    if not keranjang:
        ui.info("Transaksi dibatalkan (keranjang kosong).")
        return

    rincian = transaksi.hitung_total(keranjang)
    print(f"\nSubtotal : Rp {rincian['subtotal']:,}")
    print(f"Diskon   : -Rp {rincian['diskon']:,}")
    print(f"Pajak 10%: Rp {rincian['pajak']:,}")
    print(f"Total    : Rp {rincian['total']:,}")

    pembayaran = transaksi.input_pembayaran(rincian["total"])
    kembalian = transaksi.hitung_kembalian(rincian["total"], pembayaran)

    record = struk.buat_record(keranjang, rincian, jenis, pembayaran, kembalian)
    record["kasir"] = kasir
    transaksi.kurangi_stok(daftar_menu, keranjang)
    struk.simpan_riwayat(record)

    struk.cetak_struk(record)


def alur_kelola_menu():
    while True:
        pilihan = ui.menu_kelola()
        if pilihan is None or pilihan.startswith("5"):
            return
        if pilihan.startswith("1"):
            ui.tampilkan_menu(menu.muat_menu())
        elif pilihan.startswith("2"):
            menu.tambah_menu()
        elif pilihan.startswith("3"):
            ui.tampilkan_menu(menu.muat_menu())
            menu.ubah_menu()
        elif pilihan.startswith("4"):
            ui.tampilkan_menu(menu.muat_menu())
            menu.hapus_menu()


def alur_riwayat_transaksi():
    while True:
        pilihan = ui.menu_riwayat_transaksi()
        if pilihan is None or pilihan.startswith("3"):
            return
        if pilihan.startswith("1"):
            ui.tampilkan_detail_riwayat_transaksi(struk.muat_riwayat())
        if pilihan.startswith("2"):
            riwayat = struk.muat_riwayat()
            if not riwayat:
                ui.info("Belum ada riwayat transaksi")
                return

            nomor_transaksi = validasi.input_choice(
                "Masukan Nomor Transaksi: ", 1, len(riwayat)
            )

            struk.cetak_struk(struk.muat_riwayat()[nomor_transaksi - 1])


def main():
    ui.tampilkan_banner()
    kasir = auth.login()
    if not kasir:
        return

    while True:
        pilihan = ui.menu_utama()
        if pilihan is None or pilihan.startswith("4"):
            # ui.info("Terima kasih. Sampai jumpa!")
            ui.tampilkan_logout()
            break
        if pilihan.startswith("1"):
            alur_kelola_menu()
        elif pilihan.startswith("2"):
            alur_transaksi(kasir)
        elif pilihan.startswith("3"):
            ui.tampilkan_riwayat_transaksi(struk.muat_riwayat())
            alur_riwayat_transaksi()


if __name__ == "__main__":
    main()
