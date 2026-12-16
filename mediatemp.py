"""
william rizza
16/12/26
Titolo: Si abbia in input un numero N di misure di temperatura,
in output si vuole la media aritmetica di tali temperature
"""

n = int(input("Inserisci la quantità di misurazioni: "))
if n <= 1:
    print("attenzione: inserisci almeno 2 valori per calcolare la media")
    n = int(input("riprova: "))

somma = 0 # variabile per accumulare la somma delle temperature
i = 0     # contatore per il ciclo
while i < n:     # ciclo per leggere le temperature e calcolare la somma finché non si raggiunge il conteggio minore di n
    print("Inserisci la temperatura numero", i+1, "misurata: ")
    temperatura = float(input())
    somma = somma + temperatura
    i = i + 1

media = somma / n
print("La media aritmetica delle temperature è:", media)
