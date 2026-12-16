"""
william rizza
16/12/2026
Si abbia in input un numero intero positivo N. In output si vuole il fattoriale di N
"""


n = int(input("Inserisci un numero intero positivo:"))

while n < 0:
    print("non esiste il fattoriale di un numero negativo")
    n = int(input("Inserisci un numero intero positivo:"))

fattoriale = 1  #se n è 0 vale sempre 1
i = 1
while i <= n:
    fattoriale = fattoriale * i
    i = i + 1

print("Il fattoriale di", n, "è:", fattoriale)
