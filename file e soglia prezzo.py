#output stampa prodotti >= soglia prezzo

file = int(input("quanti file vuoi inserire?: "))

while file < 1:          # caso limite
    print("attenzione: inserisci almeno 1 file")
    file = int(input("riprova: "))
    soglia = float(input("inserisci la soglia di prezzo: "))

    i = 0

for i in range(file):
        prezzo = float(input("inserisci il prezzo del prodotto: "))
        if prezzo >= soglia:
            print("il prezzo del prodotto è maggiore o uguale alla soglia")
        else:
            print("il prezzo del prodotto è minore della soglia")
i=i+1
 


