totaal_euro = float(input("Totaalbedrag in euro? "))

# werken in centen vermijdt floating-point-afrondingen
totaal_cent = round(totaal_euro * 100)
deel_cent = totaal_cent // 3
overschot_cent = totaal_cent % 3

print(f"Elk betaalt : {deel_cent / 100:.2f} euro")
print(f"Overschot   : {overschot_cent} cent(en)")
