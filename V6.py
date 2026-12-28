def operasi(angka1, angka2):
    hitung = angka1 % angka2
    print(hitung)

operasi(20, 3)

def konversi(jumlah_koin):
    gold = jumlah_koin / 10000
    sisa1 = jumlah_koin % 10000
    silver = sisa1 / 100
    sisa2 = bronze = sisa1 % 100
    print(f'Gold: {int(gold)}',f'Silver: {int(silver)}', f"Bronze: {int(bronze)}")

konversi(2225030)

daftar_menu = ['Es teh','Soto', 'Ayam']
for item in daftar_menu:
    print (item)

daftar_harga = [1000, 2000, 3000]

def beli(menu, jumlah=1):
    if menu in daftar_menu:
        print('menu tersedia, harga: ' + str(daftar_harga[daftar_menu.index(menu)]) * jumlah)
    else:
        print('menu tidak tersedia')

def main():
    grades = []

    while True:
        try:
            raw = float(input("Next grade: "))
            grade = int(raw) if raw.is_integer() else raw
        except ValueError:
            print("Please provide a grade between 0 and 10 (-1 to stop)")
            continue

        if grade == -1:
            break
        if 0 <= grade <= 10:
            grades.append(grade)
        else:
            print("Please provide a grade between 0 and 10 (-1 to stop)")

    if not grades:
        print("You have not given any grade!")
        return

    print(f"You've given {len(grades)} grades.")
    print(f"Min: {min(grades)}, Max: {max(grades)}, Average: {sum(grades) / len(grades)}")


if __name__ == "__main__":
    main()

import sys
import time

# Inisialisasi variabel global seperti di Scratch
number_1 = 0
number_2 = 0
operation = ""
result = 0


def parse_num(text):
    val = float(text)
    return int(val) if val.is_integer() else val


def print_instructions():
    print("Welcome to the calculator")
    time.sleep(2)
    print("Provide 2 numbers and then an operation type")
    time.sleep(2)


def add_2_numbers(number_1, number_2):
    global result
    result = number_1 + number_2


def subtract_2_numbers(number_1, number_2):
    global result
    result = number_1 - number_2


def multiply_2_numbers(number_1, number_2):
    global result
    result = number_1 * number_2


def divide_2_numbers(number_1, number_2):
    global result
    result = number_1 / number_2


# --- Alur Utama (when green flag clicked) ---
if __name__ == "__main__":
    print_instructions()

    number_1 = parse_num(input("Number 1? "))
    number_2 = parse_num(input("Number 2? "))
    operation = input(
        "Operation type? (1 for addition, 2 for subtraction, 3 for multiplication, 4 for division) "
    ).strip()

    if operation == "1":
        add_2_numbers(number_1, number_2)
    else:
        if operation == "2":
            subtract_2_numbers(number_1, number_2)
        else:
            if operation == "3":
                multiply_2_numbers(number_1, number_2)
            else:
                if operation == "4":
                    if not (number_2 == 0):
                        divide_2_numbers(number_1, number_2)
                    else:
                        print("Division by zero is not possible!")
                        time.sleep(2)
                        sys.exit()  # stop all
                else:
                    print("Operation number is not correct.")
                    time.sleep(2)
                    sys.exit()  # stop all

    display_result = (
        int(result) if isinstance(result, float) and result.is_integer() else result
    )
    print(f"Result: {display_result}")
