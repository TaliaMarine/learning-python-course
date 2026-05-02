while True:
    try:
        percentage = float(input("Percentage (0 - 100)? "))
    except ValueError:
        print("Geen geldig getal.")
        continue
    if 0 <= percentage <= 100:
        break
    print("Buiten bereik.")

print(f"U koos {percentage}%.")
