getal = int(input("Welk getal controleren? "))
is_priem = getal >= 2

deler = 2
while deler * deler <= getal:
    if getal % deler == 0:
        is_priem = False
        break
    deler += 1

if is_priem:
    print(f"{getal} is een priemgetal.")
else:
    print(f"{getal} is geen priemgetal.")
