def demander_nombre(message):
   
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")
            
n1 = demander_nombre("Entrez le nombre : ")   
for i in range(n1):
    print("*"*i)         