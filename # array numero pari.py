# array numero pari


a = int (input("quanti valori all'interno dell'array vuoi inserire?: "))

while a <= 0:          # caso limite
    print("attenzione: inserisci almeno 1 valore: ")
    a = int(input("riprova: "))

i = 0

while i < a:
    n = int(input("inserisci valore: "))
    if n % 2 == 0:      
         print(n, "è un numero pari")
    else:
        print(n, "non è un numero pari")
        i=i+1





        """
        for (inizialzzazione; condizione; incremento)
        es.
        i<=0 and j>10
              or carrello true


              
        """