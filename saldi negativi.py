"""
william rizza
16/12/26
Si hanno in input N saldi di conti correnti bancari
Si vuole in output la media armonica dei soli conti correnti che hanno un saldo negativo
"""

n = int(input("Inserisci la quantità di conti correnti: "))
negativi = 0 # variabile per contare i saldi negativi
somma = 0 # variabile per accumulare la somma dei saldi negativi
i = 0     # contatore per il ciclo

while n <= 1:  # caso limite
    print("attenzione: inserisci almeno 2 conti per calcolare la media armonica")
    n = int(input("riprova: "))

while i < n:     # ciclo per leggere i saldi e calcolare la somma finché non si raggiunge il conteggio minore di n
    print("Inserisci il saldo numero", i+1, " :")
    saldo = float(input())
    if saldo < 0:
        negativi= negativi + 1
        somma = somma + 1/saldo     # aggiungo l'inverso del saldo negativo alla somma
    i = i + 1

    if negativi > 0:
        media_armonica = negativi / somma
        print("La media armonica dei saldi negativi è:", media_armonica)

    elif negativi == 0:
        print("Non ci sono saldi negativi, quindi non è possibile calcolare la media armonica")


