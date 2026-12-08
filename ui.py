import pyfiglet
import questionary
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()
FONT = "standard"


def tampilkan_banner():
    ascii_art = pyfiglet.figlet_format("Kasir Kafe", font=FONT)
    console.print(ascii_art, style="bold cyan")


def judul(teks):
    console.print(Panel(f"[bold]{teks}[/bold]", box=box.ROUNDED, border_style="green"))


def sukses(teks):
    console.print(f"[green]\u2713 {teks}[/green]")


def gagal(teks):
    console.print(f"[red]\u2717 {teks}[/red]")


def info(teks):
    console.print(f"[cyan]{teks}[/cyan]")


def menu_utama():
    return questionary.select(
        "Pilih menu:",
        choices=[
            "1. Kelola Menu",
            "2. Transaksi Baru",
            "3. Riwayat Transaksi",
            "4. Keluar",
        ],
    ).ask()


def menu_kelola():
    return questionary.select(
        "Kelola menu:",
        choices=[
            "1. Lihat Menu",
            "2. Tambah Menu",
            "3. Ubah Menu",
            "4. Hapus Menu",
            "5. Kembali",
        ],
    ).ask()


def menu_riwayat_transaksi():
    return questionary.select(
        "Pilih Menu:",
        choices=["1. Lihat Detail Menu", "2. Kembali"],
    ).ask()


def tampilkan_menu(daftar):
    if not daftar:
        info("Menu masih kosong.")
        return

    table = Table(title="Daftar Menu", show_header=True, header_style="bold cyan")
    table.add_column("ID", justify="right", style="dim")
    table.add_column("Nama", style="cyan")
    table.add_column("Kategori")
    table.add_column("Harga", justify="right")
    table.add_column("Stok", justify="right", style="green")

    for item in daftar:
        table.add_row(
            str(item["id"]),
            item["nama"],
            item["kategori"],
            f"{item['harga']:,}",
            str(item["stok"]),
        )

    console.print(table)


def tampilkan_riwayat_transaksi(riwayat):

    if not riwayat:
        info("Belum ada riwayat transaksi")
        return

    table = Table(title="Riwayat Transaksi", show_header=True, header_style="bold cyan")
    table.add_column("No", justify="right", style="dim")
    table.add_column("Waktu")
    table.add_column("Jenis", style="cyan")
    table.add_column("Total", justify="right")

    for i, daftar in enumerate(riwayat, start=1):
        table.add_row(str(i), daftar["waktu"], daftar["jenis"], str(daftar["total"]))

    console.print(table)
