import keyword

for slowo in ["for", "print", "break", "done", "bad"]:
    if keyword.iskeyword(slowo):
        print(f"'{slowo}' jest słowem kluczowym")
    else:
        print(f"'{slowo}' nie jest słowem kluczowym")
