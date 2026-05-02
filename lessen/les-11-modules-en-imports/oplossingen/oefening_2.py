import math

a = float(input("Eerste rechthoekszijde? "))
b = float(input("Tweede rechthoekszijde? "))

c = math.sqrt(a ** 2 + b ** 2)
print(f"Schuine zijde: {c:.2f}")
