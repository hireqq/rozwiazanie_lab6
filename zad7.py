from datetime import date, datetime

MIESIACE = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
            "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]


def ladna_data(d):
    return f"{d.day} {MIESIACE[d.month - 1]} {d.year}"


dzis = date.today()
ostatnie_lab = datetime.strptime(input("Podaj datę ostatnich laboratoriów (dd.mm.rrrr): "), "%d.%m.%Y").date()
kolokwium = date(2024, 12, 17)

print(f"Dzisiaj jest {ladna_data(dzis)}.")
print(f"Od ostatnich laboratoriów ({ladna_data(ostatnie_lab)}) minęło {(dzis - ostatnie_lab).days} dni.")

roznica = (kolokwium - dzis).days
if roznica > 0:
    print(f"Do kolokwium ({ladna_data(kolokwium)}) zostało {roznica} dni.")
elif roznica == 0:
    print(f"Kolokwium jest dzisiaj ({ladna_data(kolokwium)})!")
else:
    print(f"Kolokwium ({ladna_data(kolokwium)}) odbyło się {-roznica} dni temu.")
