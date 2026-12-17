""""
william rizza
16/12/2026
Si hanno in input due numeri reali A e B
e una successione di numeri reali che termina con il valore 0
Si vuole in output la somma dei soli numeri compresi tra A e B
"""

# due numeri che rappresentano gli estremi da considerare
a = float(input("Inserisci A: "))
b = float(input("Inserisci B: "))

# successione di numeri reali che termina con il valore 0
successione = float(input("Inserisci la successione (0 per terminare): "))

# variabile per accumulare la somma dei numeri compresi tra A e B
somma = 0

while successione != 0:
    if a < successione < b:  
        somma = somma + successione
    successione = float(input("Inserisci un numero reale (0 per terminare): "))

print("La somma dei numeri compresi tra", a, "e", b, "è:", somma)
