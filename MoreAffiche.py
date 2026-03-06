from tabulate import tabulate
from colorama import Fore,Style
import json
from dataclasses import dataclass
from itertools import product

@dataclass
class MoreAffiche:
    
    @staticmethod
    def Optimal_Number():
        with open("production_avicole.json","r") as f:
            donnees= json.load(f)
            
        produits=donnees["produits"] 
        
        tableau=[]
        for i,letter in produits.items():
            lignes=[
                i,
                letter["oeufs"],
                letter["fruits"],
                letter["sucre"],
                letter["emballages"],
                letter["temps"],
                letter["profit"]
                
            ]
            tableau.append(lignes)
        
        entete = ["PRODUITS",'oeufs',"fruits","sucre","emballages",'temps','profit']
        print(Fore.LIGHTYELLOW_EX+"=========Le Nombre Optimal des produit========="+Style.RESET_ALL)
        table = tabulate(tableau,headers=entete,tablefmt="grid",numalign="center")
        print(table)
    @staticmethod    
    def TotalProfit():
        with open("production_avicole.json","r") as f:
            donnees=json.load(f)
            produits=donnees["contraintes"] 
            print(Fore.CYAN+"Pour ")   
            print(produits)
            

MoreAffiche.TotalProfit()