#Écrire un algorithme qui demande un nombre N et calcule la somme de tous les 
#entiers de 1 jusqu'à N (ex: si N=3, somme = 1+2+3 = 6)

def demander_nombre(message):
   
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")
            
n1=demander_nombre("Entrez le nombre: ") 
n=list(range(n1+1))
print(n)
print(sum(n))           

