def input_integer(prompt, minimum=None):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Masukan harus berupa angka bulat. Coba lagi.")
            continue

        if minimum is not None and value < minimum:
            print(f"  Angka minimal {minimum}. Coba lagi.")
            continue

        return value


def input_choice(prompt, first, last):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print(f"  Pilih angka {first}-{last}. Coba lagi.")
            continue

        if value < first or value > last:
            print(f"  Pilih angka {first}-{last}. Coba lagi.")
            continue

        return value


def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("  Teks tidak boleh kosong. Coba lagi.")
            continue
        return value


def input_yes_no(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ("y", "ya", "yes"):
            return True
        if value in ("t", "tidak", "n", "no"):
            return False
        print("  Jawab 'y' (ya) atau 't' (tidak). Coba lagi.")
