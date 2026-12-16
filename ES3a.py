a = float(input("Inserisci il valore di a: "))
b = float(input("Inserisci il valore di b: "))
c = float(input("Inserisci il valore di c: "))

# Rotazione: a prende c, b prende a, c prende b

c= a+b+c
a= c-a-b
b= c-a-b
c= c-b-a
print("Dopo la rotazione:" , "a =", a, ", b =", b, ", c =", c)


