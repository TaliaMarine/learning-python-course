metingen = [18.2, 19.0, 21.5, 17.8, 20.1, 22.3, 16.5]

gemiddelde = sum(metingen) / len(metingen)
max_temp = max(metingen)
min_temp = min(metingen)

boven_gemiddeld = []
for t in metingen:
    if t > gemiddelde:
        boven_gemiddeld.append(t)

print(f"Gemiddelde       : {gemiddelde:.1f}")
print(f"Maximum          : {max_temp:.1f}")
print(f"Minimum          : {min_temp:.1f}")
print(f"Boven gemiddeld  : {boven_gemiddeld}")
