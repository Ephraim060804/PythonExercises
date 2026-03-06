from colorama import Style,Fore

#Écrire un algorithme qui demande l'âge de l'utilisateur et affiche si la 
#personne est "Majeure" (18 ans ou plus) ou "Mineure"


while True: 
    try:
       print("="*50) 
       age=int(input(Fore.YELLOW+" Entrer votre age:   "+Style.RESET_ALL))
       print("="*50) 
    except ValueError:
        print(Fore.RED+"Erreur de saisie"+ Style.RESET_ALL)   
        
    if 0<= age <= 18 :
        print(Fore.BLUE+"Vous etes Mineur "+Style.RESET_ALL)
        break
    if age >=18:
        print(Fore.BLUE+"Bien vous etes un Majeur"+Style.RESET_ALL)
        break
    else:
        print(Fore.GREEN +"Impossible erreur fatale"+Style.RESET_ALL)
           
       
           
             
    
    

        
        
        