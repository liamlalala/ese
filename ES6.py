# Un negoziante per ogni spesa di importo superiore
# a 100 € effettua uno sconto del 5%
# del 10% per ogni spesa superiore a 300 €
# Scrivere un programma che richieda
# all'utente l'ammontare della spesa e
# visualizzi quindi l'importo effettivo da pagare


spesa = float(input("Inserisci l'ammontare della spesa in €:"))

if spesa > 300:
    sconto = spesa * 0.10
    s=10
    print("sconto applicato:", s, "%")


elif spesa > 100:
    sconto = spesa * 0.05
    s=5
    print("sconto applicato:", s, "%")


else:
    sconto = 0
    print("mi spiace, nessuno sconto applicato")
    print()

totale = spesa - sconto
print("Importo da pagare:", totale, "€")
