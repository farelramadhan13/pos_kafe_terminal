# ui.py
# All terminal UI: banner, menus, styled status messages.

import pyfiglet
import questionary
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()
FONT = "standard"


def tampilkan_banner():
    """Print the cafe name as ASCII art."""
    ascii_art = pyfiglet.figlet_format("KAFE SEDERHANA", font=FONT)
    console.print(ascii_art, style="bold yellow")


def judul(teks):
    """Print a section title inside a rounded panel."""
    console.print(Panel(f"[bold]{teks}[/bold]", box=box.ROUNDED, border_style="green"))


def sukses(teks):
    """Print a green success message."""
    console.print(f"[green]\u2713 {teks}[/green]")


def gagal(teks):
    """Print a red error message."""
    console.print(f"[red]\u2717 {teks}[/red]")


def info(teks):
    """Print a cyan info message."""
    console.print(f"[cyan]{teks}[/cyan]")


def menu_utama():
    """Show the main menu. Return the chosen label or None."""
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
    """Show the menu-management submenu. Return the chosen label or None."""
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

 
def menu_


def tampilkan_menu(daftar):
    """Print the menu list as a styled table."""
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
  table.add_column("no", justify="right", style="dim")
  table.add_column("waktu")
  table.add_column("jenis", style="cyan")
  table.add_column("total", justify="right")

  for i, daftar in enumerate(riwayat,start=1):
    table.add_row(
      str(i),
      daftar["waktu"],
      daftar["jenis"],
      str(daftar["total"])
    )

  console.print(table)
  