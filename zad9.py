import math
import keyword

for nazwa, obiekt in [("math", math), ("tuple", tuple), ("keyword", keyword)]:
    funkcje = [n for n in dir(obiekt) if not n.startswith("_") and callable(getattr(obiekt, n))]
    print(f"{nazwa}: {', '.join(funkcje)}")
    print()
