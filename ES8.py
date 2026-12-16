# Durante un esperimento di fisica
# si ripete la misura del tempo di oscillazione di un pendolo per tre volte
# ottenendo valori di volta in volta diversi
# Per questo motivo, si decide di esprimere la misura attraverso il valor medio
# e di indicare l’incertezza mediante la semidispersione massima
# cioè la semidifferenza tra i valori massimo e minimo: (t max – t min ) / 2
# Scrivere un programma che, richiesti in input i tre tempi in secondi
# visualizzi la misura completa nel formato: t medio ± incertezza
# Per esempio, inserendo i tempi: 4.5, 4.7, 4.6, l’output del programma deve essere: (4.6 ± 0.1) s


t1 = float(input("Inserisci il primo tempo di oscillazione in secondi: "))
t2 = float(input("Inserisci il secondo tempo di oscillazione in secondi: "))
t3 = float(input("Inserisci il terzo tempo di oscillazione in secondi: "))

t_medio = (t1 + t2 + t3) / 3
incertezza = (max(t1, t2, t3) - min(t1, t2, t3)) / 2

print("semidispersione massima ", t_medio, "±",  incertezza)

