try:
    a = float(input("Teller? "))
    b = float(input("Noemer? "))
    resultaat = a / b
except ValueError:
    print("Ongeldig getal.")
except ZeroDivisionError:
    print("Delen door nul gaat niet.")
else:
    print(f"Resultaat: {resultaat}")
