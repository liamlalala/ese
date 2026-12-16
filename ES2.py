# area cerchio: 2 * pigreco * r
#circonferenza cerchio: pigreco * r quadro

import math

r = float(input("Inserisci il raggio r della circonferenza: "))

lunghezza = 2 * math.pi * r
area = math.pi * (r ** 2)

print("Lunghezza della circonferenza:", lunghezza)
print("Area del cerchio:", area)
