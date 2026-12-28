a = 0
while a <= 5:
    print(a)
    a +=1

angka = [19, 120, 49]
operasi = []
for item in angka: 
    operasi.append(item * 3)
print(operasi)

for i in range(1, 4):
    print("Percobaan ke-", i)

baterai = 21

while baterai < 100:
    baterai += 20
    print(f"Mengisi daya... sekarang {baterai}%")

print("Baterai penuh.")

nilai_ujian = [60, 85, 70, 90, 75]
nilai_lulus = []

for nilai in nilai_ujian:
    if nilai >= 75:
        nilai_lulus.append(nilai)

print(nilai_lulus)  # Output: [85, 90, 75]

nilai_ujian = [60, 85, 70, 90]
status = ["Lulus" if n >= 75 else "Remedial" for n in nilai_ujian]

print(status)  # Output: ['Remedial', 'Lulus', 'Remedial', 'Lulus']

import time

available_pizzas = ["Margherita", "Pepperoni", "Hawaiian", "Veggie"]
pizza_order = []
total_price = 0

print("Hello!")
time.sleep(2)

continue_ordering = True

while not (continue_ordering == False):
    answer = input("Do you want to add a pizza? (yes/no) ")
    if answer == "yes":
        valid_pizza_choice = False
        while not (valid_pizza_choice == True):
            answer = input("What pizza do you want? (provide a number) ")
            pizza_choice = int(answer)
            if pizza_choice > 0 and pizza_choice < len(available_pizzas) + 1:
                pizza_order.append(available_pizzas[pizza_choice - 1])
                total_price += 10
                print("Adding " + available_pizzas[pizza_choice - 1] + " pizza to the list")
                valid_pizza_choice = True
            else:
                print("Please choose a correct number.")
            time.sleep(2)
    else:
        continue_ordering = False

print("You have to pay " + str(total_price) + "€.")
time.sleep(2)

valid_tip = False
while not (valid_tip == True):
    answer = float(input("What tip do you want to leave (0-25%)? "))
    if answer > -1 and answer < 26:
        valid_tip = True
    else:
        print("Please provide a correct number.")
        time.sleep(1)

total_price = total_price + total_price * answer / 100
print("Thank you! The price is now " + str(total_price) + "€. Pizzas are on the way!")
