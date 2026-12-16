# Formalizzare un algoritmo  che legga le lunghezze dei 
# tre lati di un triangolo a,b,c
# e ne calcoli il perimetro e l'area S,
# quest'ultima tramite la formula di Erone S=√p(p-a)(p-b)(p-c),
# in cui p è il semiperimetro

import math

a = float(input("Inserisci il lato a: "))
b = float(input("Inserisci il lato b: "))
c = float(input("Inserisci il lato c: "))

if a + b > c and a + c > b and b + c > a:
    perimetro = a + b + c
    p = perimetro / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    print("Perimetro:" , perimetro)
    print("Area di Erone:" , area)
else:
    print("I tre lati inseriti non possono formare un triangolo.")