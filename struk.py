import datetime

from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

import storage

NAMA_KAFE = "KAFE SEDERHANA"

console = Console()


def waktu_sekarang():
    return datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")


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
    jenis_text = record["jenis"]
    if record["jenis"] == "dine-in":
        jenis_text += f" (Meja {record['nomor_meja']})"

    header = (
        f"[bold yellow]{NAMA_KAFE}[/bold yellow]\n"
        f"[dim]{record['waktu']}[/dim]\n{jenis_text}"
    )
    console.print(Panel(header, box=box.DOUBLE, border_style="blue"))

    table = Table(show_header=True, box=box.SIMPLE)
    table.add_column("Item", style="cyan")
    table.add_column("Jml", justify="right")
    table.add_column("Harga", justify="right")
    table.add_column("Subtotal", justify="right", style="green")

    for item in record["items"]:
        table.add_row(
            item["nama"],
            str(item["jumlah"]),
            f"{item['harga']:,}",
            f"{item['subtotal']:,}",
        )

    table.add_row("Subtotal", "", "", f"{record['subtotal']:,}")
    table.add_row("Diskon", "", "", f"-{record['diskon']:,}")
    table.add_row("Pajak 10%", "", "", f"{record['pajak']:,}")
    table.add_row("[bold]TOTAL[/bold]", "", "", f"[bold]{record['total']:,}[/bold]")
    table.add_row("Bayar", "", "", f"{record['pembayaran']:,}")
    table.add_row("Kembalian", "", "", f"{record['kembalian']:,}")

    console.print(Align.center(table))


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
