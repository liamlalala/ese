a = float(input("Inserisci il coefficiente a: "))
b = float(input("Inserisci il coefficiente b: "))

if a != 0:
    x = b / a
    print("La x vale =", x)
elif b == 0:
    print("Equazione indeterminata (infinite soluzioni)")
else:
    print("Equazione impossibile (nessuna soluzione)")