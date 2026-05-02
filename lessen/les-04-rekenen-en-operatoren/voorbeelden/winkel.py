prijs_per_stuk = 2.75
aantal = 17
btw_tarief = 0.21

subtotaal = prijs_per_stuk * aantal
btw_bedrag = subtotaal * btw_tarief
totaal = subtotaal + btw_bedrag

print(f"Subtotaal : {subtotaal:.2f}")
print(f"Btw       : {btw_bedrag:.2f}")
print(f"Totaal    : {totaal:.2f}")
