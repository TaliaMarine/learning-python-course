import random

worpen = []
for _ in range(10):
    worpen.append(random.randint(1, 6))

print(f"Worpen: {worpen}")

for waarde in range(1, 7):
    print(f"{waarde}: {worpen.count(waarde)} keer")
