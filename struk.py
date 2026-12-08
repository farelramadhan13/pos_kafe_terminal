import datetime
import storage

from rich.console import Console

NAMA_KAFE = "KAFE SEDERHANA"
ALAMAT = "Jl. Contoh No. 1"
TELEPON = "Telp. 08xx-xxxx"
LEBAR = 32

console = Console()


def waktu_sekarang():
    return datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def rupiah(angka):
    return f"{angka:,}".replace(",", ".")


def baris(kiri, kanan, warna=None):
    tulis(kiri + " " + kanan.rjust(LEBAR - len(kiri) - 1), warna)


def tulis(teks, warna=None):
    console.print(teks, style=warna, markup=False, highlight=False)


def garis(simbol):
    tulis(simbol * LEBAR, "blue")


def buat_record(keranjang, rincian, jenis_pesanan, pembayaran, kembalian):
    return {
        "waktu": waktu_sekarang(),
        "jenis": jenis_pesanan["jenis"],
        "nomor_meja": jenis_pesanan["nomor_meja"],
        "items": [dict(item) for item in keranjang],
        "subtotal": rincian["subtotal"],
        "diskon": rincian["diskon"],
        "pajak": rincian["pajak"],
        "total": rincian["total"],
        "pembayaran": pembayaran,
        "kembalian": kembalian,
    }


def cetak_struk(record):
    tanggal, jam = record["waktu"].split()

    print()
    garis("=")
    tulis(NAMA_KAFE.center(LEBAR), "bold yellow")
    tulis(ALAMAT.center(LEBAR), "dim")
    tulis(TELEPON.center(LEBAR), "dim")
    garis("=")

    baris(tanggal, jam, "dim")
    if record["jenis"] == "dine-in":
        baris("Dine-in", f"Meja {record['nomor_meja']}")
    else:
        tulis("Takeaway")
    baris("Kasir", record.get("kasir", "-"))
    garis("-")

    for item in record["items"]:
        tulis(item["nama"], "cyan")
        baris(
            f"  {item['jumlah']} x {rupiah(item['harga'])}",
            rupiah(item["subtotal"]),
            "green",
        )

    garis("-")
    baris("Subtotal", rupiah(record["subtotal"]))
    if record["diskon"] > 0:
        baris("Diskon", "-" + rupiah(record["diskon"]))
    baris("Pajak 10%", rupiah(record["pajak"]))
    garis("-")
    baris("TOTAL", rupiah(record["total"]), "bold green")
    baris("Tunai", rupiah(record["pembayaran"]))
    baris("Kembali", rupiah(record["kembalian"]))

    garis("=")
    tulis("TERIMA KASIH".center(LEBAR), "bold yellow")
    tulis("Silakan datang kembali".center(LEBAR), "dim")
    garis("=")
    print("\n")


def muat_riwayat():
    return storage.load_json("riwayat.json", [])


def simpan_riwayat(record):
    riwayat = muat_riwayat()
    riwayat.append(record)
    storage.save_json("riwayat.json", riwayat)


def lihat_riwayat():
    riwayat = muat_riwayat()
    if not riwayat:
        print("Belum ada riwayat transaksi.")
        return

    print("\n=== Riwayat Transaksi ===")
    for i, record in enumerate(riwayat, start=1):
        print(
            f"{i}. {record['waktu']} | {record['jenis']} | Total Rp {record['total']:,}"
        )
