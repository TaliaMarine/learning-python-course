uren = int(input("Hoeveel uren geparkeerd? "))

if uren <= 1:
    bedrag = 0
elif uren <= 3:
    bedrag = 2 * (uren - 1)
else:
    bedrag = 2 * 2 + 3 * (uren - 3)

# Maximum 20 euro per dag
if bedrag > 20:
    bedrag = 20

print(f"Te betalen: {bedrag} euro")
