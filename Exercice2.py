#Écrire un algorithme qui demande quatre nombres à l'utilisateur et affiche les 
#nombres du plus grand au plus petit.

def demander_nombre(message):
   
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")


n1 = demander_nombre("Entrez le premier nombre : ")
n2 = demander_nombre("Entrez le deuxième nombre : ")
n3 = demander_nombre("Entrez le troisième nombre : ")
n4 = demander_nombre("Entrez le quatrième nombre : ")


nombres = [n1, n2, n3, n4]

nombres.sort(reverse=True)

print("Les nombres du plus grand au plus petit sont :")
for n in nombres:
    print(n)
