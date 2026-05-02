temperatuur = float(input("Temperatuur in °C? "))

if temperatuur < 0:
    print("Vries op straat.")
elif temperatuur <= 20:
    print("Aangenaam.")
else:
    print("Warm.")
