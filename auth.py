import pwinput

AKUN = {"admin": "1234", "kasir": "5678"}
PIN = "1234"
MAKSIMAL_PERCOBAAN = 3


def login():
    for percobaan in range(1, MAKSIMAL_PERCOBAAN + 1):
        print(f"\nLogin kasir (percobaan {percobaan}/{MAKSIMAL_PERCOBAAN})")
        username = input("Username: ").strip()
        pin = pwinput.pwinput(prompt="PIN: ", mask="*")

        if username in AKUN and pin == AKUN[username]:
            print("Login berhasil. Selamat datang!")
            return username

        sisa = MAKSIMAL_PERCOBAAN - percobaan
        print("Username atau PIN salah.")
        if sisa > 0:
            print(f"Sisa percobaan: {sisa}.")

    print("Percobaan habis. Program ditutup.")
    return None
