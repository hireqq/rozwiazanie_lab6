import time

sekundy = int(input("Podaj liczbę sekund: "))
while sekundy > 0:
    print(f"Pozostało: {sekundy} s")
    time.sleep(1)
    sekundy -= 1
print("Koniec czasu!")
