getallen = [3, 8, 12, 17, 22, 27, 31, 38, 44, 55]

positief_even = [x for x in getallen if x > 0 and x % 2 == 0]
groter_dan_20 = [x for x in positief_even if x > 20]
laatste_drie = groter_dan_20[-3:] if len(groter_dan_20) >= 3 else groter_dan_20

print(f"Positief + even : {positief_even}")
print(f"> 20            : {groter_dan_20}")
print(f"Laatste drie    : {laatste_drie}")

# Zet breakpoints aan het einde van elke filterstap.
# In Watch: len(resultaat) en resultaat[-1] if resultaat else None.
# Noteer hier de evolutie van beide waarden:
#   stap 1: ...
#   stap 2: ...
#   stap 3: ...
