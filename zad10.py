import math
import random

a = int(input("Podaj początek przedziału (liczba dodatnia): "))
b = int(input("Podaj koniec przedziału: "))
while a <= 0 or b < a:
    print("Przedział musi zawierać liczby dodatnie, a koniec nie może być mniejszy od początku.")
    a = int(input("Podaj początek przedziału (liczba dodatnia): "))
    b = int(input("Podaj koniec przedziału: "))

krotka = tuple(random.randint(a, b) for _ in range(10))
srednia = math.prod(krotka) ** (1 / len(krotka))

print("Krotka:", krotka)
print(f"Średnia geometryczna: {srednia:.4f}")
