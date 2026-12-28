daftar_menu = ['Es teh','Soto','Ayam']
for item in daftar_menu:
    print (item)

print(daftar_menu[0])
print(daftar_menu[2])
print(len(daftar_menu))
print(daftar_menu.index('Soto'))
daftar_menu.append('Nasi goreng')
daftar_menu.remove(daftar_menu[2])

menu_tambahan = ['Perkedel']
daftar_menu.append(menu_tambahan)
daftar_menu.extend(menu_tambahan)

for item in daftar_menu:
    print (item)

daftar_menu = ['Es teh','Soto','Ayam']
daftar_harga = [1000, 2000, 3000]
masukkan = input('Masukkan nama: ')

if masukkan in daftar_menu:
    print('menu tersedia, harga: ' + str(daftar_harga[daftar_menu.index(masukkan)]))
else:
    print('menu tidak tersedia')

import time

# Mendefinisikan daftar bahan terlebih dahulu
ingredient_list = ["gula", "tepung", "telur", "mentega", "susu"]

score = 0
print("Hello, you have to guess 3 ingredients from the ...")
time.sleep(3)

# Tebakan 1
ingredient_1 = input("Ingredient 1? ")
if ingredient_1 in ingredient_list:
    print(f"You have successfully guessed {ingredient_1}")
    score += 1
else:
    print("uh oh, your guess is wrong!")
time.sleep(2)

# Tebakan 2
ingredient_2 = input("Ingredient 2? ")
if ingredient_2 in ingredient_list:
    print(f"You have successfully guessed {ingredient_2}")
    score += 1
else:
    print("uh oh, your guess is wrong!")
time.sleep(2)

# Tebakan 3
ingredient_3 = input("Ingredient 3? ")
if ingredient_3 in ingredient_list:
    print(f"You have successfully guessed {ingredient_3}")
    score += 1
else:
    print("uh oh, your guess is wrong!")

print(f"Game over, you have {score} points!")
print("Daftar bahan yang sebenarnya adalah:", ingredient_list)
