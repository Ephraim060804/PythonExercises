#Écrire un algorithme qui demande un nombre entier positif et détermine s'il est 
#premier

def demander_nombre(message):
   
    while True:
        try:
            n= int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")
            
        if n/1==n:
            print("c'est un nombre premier ")    
            
        elif n/n==1:
            print("c'est un nombre premier")  
        else:
            print("Error")  
            
            
            

n1 = demander_nombre("Entrez un entier: ")               
