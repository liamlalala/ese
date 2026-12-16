# eqauzione di 2 grado: ax^2 + bx + c = 0
# discriminante: d = b^2 - 4ac

import math

a = float(input("Inserisci a: "))
b = float(input("Inserisci b: "))
c = float(input("Inserisci c: "))

if a == 0:
    print("Non è un'equazione di secondo grado (a = 0)")
else:
    delta = (b ** 2) - (4 * a * c)
    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2 * a)
        x2 = (-b + math.sqrt(delta)) / (2 * a)
        print("Due soluzioni reali distinte: x1 =", x1, "e x2 =", x2)
    elif delta == 0:
        x = -b / (2 * a)
        print("Due soluzioni reali coincidenti: x1 = x2 =", x)
    else:
        print("Nessuna soluzione reale (delta < 0).")