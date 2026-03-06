#Écrire un algorithme qui calcule la factorielle d'un nombre n
import math
from colorama import *

def demander_nombre(message):
   
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")
            
n1 = demander_nombre("Entrez un entier: ")             

print(f"{Fore.YELLOW}"+ f"{math.factorial(n1)}" +f"{Style.RESET_ALL}")