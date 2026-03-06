#Écrire un algorithme qui demande un nombre entier et détermine s'il est pair 
#ou impair
from colorama import * 

def demander_nombre(message):
   
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

print(Fore.YELLOW+"""\t             ::::::::::::::
                     :::        :::
                     ::::::::::::::
                     :::        :::
                     :::        :::
                      
      """+Style.RESET_ALL)            
n1 = demander_nombre("Entrez un entier: ")   
if n1 %2==0:
    print("il s'agit d'un entier pair")
else:
    print("il s'agit d'un entier impair")         
    
