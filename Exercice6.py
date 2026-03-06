#Écrire un algorithme qui demande un nombre compris entre 10 et 20. Tant que la 
#réponse n'est pas correcte, l'algorithme doit redemander le nombre avec un 
#message : "Plus grand !" si c'est inférieur à 10, ou "Plus petit !" si c'est 
#supérieur à 20

def demander_nombre(message):
   
    while True:
        try:
            n=int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")
            
        
        if n<10:
            print("Entre un nombre superieure à 10 ou egale à 10")    
            
        elif n>20:
            print("Entre un nombre inferieur à 20 ou egale à 20")  
        else:
            return "good"      
n1=demander_nombre("Entrez le nombre: ") 