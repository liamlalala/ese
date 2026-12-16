# Su una linea ferroviaria, rispetto alla tariffa piena,
# gli utenti pensionati usufruiscono di uno sconto del 10%,
# gli studenti del 15% e i disoccupati del 25%. 
# Codificando i pensionati con un 1, gli studenti con un 2 e i disoccupati con una 3,
# scrivere un programma che,
# richiesto il costo di un biglietto e l'eventuale condizione particolare dell'utente,
# visualizzi l'importo da pagare.

costo = float(input("Inserisci il costo del biglietto pieno (€): "))

while costo==0:
    print("Il costo del biglietto non può essere 0")
    costo = float(input("riprova: "))

else:
    print("categoria biglietto:\n"
          "1 = Pensionato\n"
          "2 = Studente\n"
          "3 = Disoccupato\n"
          "0 = Nessuna")

categoria = int(input("Inserisci la categoria: "))

if categoria == 1:
    s=print("hai diritto ad uno sconto del 10%")
    print("categoria inserita: ", categoria)
    sconto = 0.10
elif categoria == 2:
    s=print("hai diritto ad uno sconto del 15%")
    print("categoria inserita: ", categoria)
    sconto = 0.15
elif categoria == 3:
    s=print("hai diritto ad uno sconto del 25%")
    print("categoria inserita: ", categoria)
    sconto = 0.25
else:
    print("categoria inserita: ", categoria)
    print("mi spiace, nessuno sconto applicato")
    sconto = 0.0

importo_finale = costo * (1 - sconto)
print("Importo da pagare: ", importo_finale, "€")