import random

liczby = list(range(1, 50))
wylosowane = sorted(random.sample(liczby, 6))
print("Wyniki losowania Dużego Lotka:", *wylosowane)
