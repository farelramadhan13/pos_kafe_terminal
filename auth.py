# auth.py
# Cashier login with username, PIN, and a 3-attempt limit.

import pwinput

USERNAME = "admin"
PIN = "1234"
MAKSIMAL_PERCOBAAN = 3


def login():
    """Ask for username and PIN. Return True on success."""
    for percobaan in range(1, MAKSIMAL_PERCOBAAN + 1):
        print(f"\nLogin kasir (percobaan {percobaan}/{MAKSIMAL_PERCOBAAN})")
        username = input("Username: ").strip()
        pin = pwinput.pwinput(prompt="PIN: ", mask="*")

        if username == USERNAME and pin == PIN:
            print("Login berhasil. Selamat datang!")
            return True

        sisa = MAKSIMAL_PERCOBAAN - percobaan
        print("Username atau PIN salah.")
        if sisa > 0:
            print(f"Sisa percobaan: {sisa}.")

    print("Percobaan habis. Program ditutup.")
    return False
