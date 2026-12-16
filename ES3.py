a = float(input("Inserisci il valore di a: "))
b = float(input("Inserisci il valore di b: "))
c = float(input("Inserisci il valore di c: "))

# Rotazione: a prende c, b prende a, c prende b

a, b, c = c, a, b

print("Valori ruotati: a =" , a, ", b", b,", c =", c)