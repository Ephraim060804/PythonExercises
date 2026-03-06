from tabulate import tabulate
import pyfiglet
from colorama import *
import json
from dataclasses import dataclass
from Optimisation import Optimisation

@dataclass
class Avicole:
    

    print(Fore.BLUE+f"{pyfiglet.figlet_format("AVIPRO PLUS", font="standard")} "+Style.RESET_ALL)
    
    @staticmethod
    def Tableau():

        with open("production_avicole.json","r") as f:
            donnees = json.load(f)
                

            produit=donnees["ressources_disponibles"]
            

            tableau = []
            for nom_produit, caracteristiques in produit.items():
                ligne = [
                    nom_produit,
                    caracteristiques["oeufs"],
                    caracteristiques["fruits"],
                    caracteristiques["sucre"],
                    caracteristiques["emballages"],
                    
                ]
                tableau.append(ligne)

            # Afficher le tableau
            entetes = ["X", "Œufs frais", "Fruits locaux","Sucre","Emballages" ]
            print(Fore.YELLOW + "\n=== RESSOURCES DISPONIBLE ===" + Style.RESET_ALL)
            print(tabulate(tableau, headers=entetes, tablefmt="grid", numalign="center"))
            while True:
                        try:
                            next = input("[Continuer]: C ou [Retour]:R ===>> ")
                            if next=="C":
                                return "Continu"
                            elif next=="R":
                                return Avicole.Liste_Fonctions()
                        
                        except ValueError:
                            print(Fore.RED +"ERROR"+Style.RESET_ALL)
                            
    @staticmethod        
    def Contraintes_production():
        
        print("En raison des ressource quotidienne des contrainte ont ete mis en place  ")
        
        print(Fore.MAGENTA+"""1. La demande minimale quotidienne est de :
                                - 20 lots de BEO
                                - 15 lots de SPA
                                - 10 lots de LPV
                                
                              2. Pour des raisons d'équilibre de production, le nombre total de lots 
                              produits ne doit pas dépasser 100 par jour.
                              
                              3. Le ratio entre BEO et SPA ne doit pas dépasser 2:1 (pas plus de 2 fois 
                              plus de BEO que de SPA). """+Style.RESET_ALL)
        
        while True:
            try:
                next = input("[Continuer]: C ou [Retour]:R ===>> ")
                if next=="C" or next=="c":
                    pass
                elif next=="R" or next=="r":
                    return Avicole.Liste_Fonctions()
            
            except ValueError:
                 print(Fore.RED +"ERROR"+Style.RESET_ALL)
                
        
        
        
    def Liste_Fonctions():
            
        print(Fore.BLUE+"""
              ======================================
              [[[[[[[      FONCTIONs         ]]]]]]]
              ======================================
              """+Style.RESET_ALL)       
        
        option=["Voir les Ressources disponibles","Lire les contraintes de production","Chercher la combinaison qui maximise le profit"," Afficher plus"]
        for i,letter in enumerate(option):
            print(f"\t {i+1}.{letter}")
            
        while True:
            try:
                next =int ( input("===>> "))
                if next==1:
                    return Avicole.Tableau()
                elif next==2:
                    return Avicole.Contraintes_production()
                elif next ==3:
                    print(Optimisation.Calcul_Optimal())
                    while True:
                        try:
                            next = input("[Continuer]: C ou [Retour]:R ===>> ")
                            if next=="C":
                                return "Continu"
                            elif next=="R":
                                return Avicole.Liste_Fonctions()
                        
                        except ValueError:
                            print(Fore.RED +"ERROR"+Style.RESET_ALL)
                            
                
                elif next == 4:
                    
                    option=["Nombre optimal de lots pour chaque produit","Profit total maximal","Utilisation des ressources","Éventuel gaspillage"]
                    for i,letter in enumerate(option):
                        print(f"\t {i+5}.{letter}")
                else:
                    
                    print(Fore.RED+"Entrez une clef valide " + Style.RESET_ALL)        
                               
                            
            except ValueError:
                 print(Fore.RED +"ERROR"+Style.RESET_ALL)    
            
            
            
            
Avicole.Liste_Fonctions()         