from dataclasses import dataclass
from itertools import product
from colorama import *
import json

#la classe à ete genere par l'IA
@dataclass
class Optimisation:
    
    @staticmethod
    def Calcul_Optimal():
        with open("production_avicole.json","r") as f:
            donnees = json.load(f)
        
        ressources = donnees["ressources_disponibles"]
        produits = donnees["produits"]
        
        # Contraintes minimales
        min_BEO, min_SPA, min_LPV = 20, 15, 10
        max_total = 100
        
        meilleur_profit = 0
        meilleure_combinaison = None
        
        # Boucle brute force (simple mais efficace pour petit espace)
        for BEO in range(min_BEO, max_total+1):
            for SPA in range(min_SPA, max_total+1):
                for LPV in range(min_LPV, max_total+1):
                    
                    total = BEO + SPA + LPV
                    if total > max_total:
                        continue
                    
                    # Ratio BEO/SPA
                    if SPA > 0 and BEO > 2*SPA:
                        continue
                    
                    # Consommation
                    oeufs = BEO*produits["BEO"]["oeufs"] + SPA*produits["SPA"]["oeufs"] + LPV*produits["LPV"]["oeufs"]
                    fruits = BEO*produits["BEO"]["fruits"] + SPA*produits["SPA"]["fruits"] + LPV*produits["LPV"]["fruits"]
                    sucre = BEO*produits["BEO"]["sucre"] + SPA*produits["SPA"]["sucre"] + LPV*produits["LPV"]["sucre"]
                    emballages = BEO*produits["BEO"]["emballages"] + SPA*produits["SPA"]["emballages"] + LPV*produits["LPV"]["emballages"]
                    temps = BEO*produits["BEO"]["temps"] + SPA*produits["SPA"]["temps"] + LPV*produits["LPV"]["temps"]
                    
                    # Vérifier ressources
                    if oeufs > ressources["oeufs"] or fruits > ressources["fruits"] or sucre > ressources["sucre"] or emballages > ressources["emballages"] or temps > ressources["temps"]:
                        continue
                    
                    # Profit
                    profit = BEO*produits["BEO"]["profit"] + SPA*produits["SPA"]["profit"] + LPV*produits["LPV"]["profit"]
                    
                    if profit > meilleur_profit:
                        meilleur_profit = profit
                        meilleure_combinaison = (BEO, SPA, LPV, oeufs, fruits, sucre, emballages, temps)
        
        if meilleure_combinaison:
            BEO, SPA, LPV, oeufs, fruits, sucre, emballages, temps = meilleure_combinaison
            print(Fore.GREEN+"=== OPTIMISATION DE PRODUCTION AVIPROD PLUS ==="+Style.RESET_ALL)
            print(f"BEO : {BEO} lots\nSPA : {SPA} lots\nLPV : {LPV} lots")
            print(f"Profit total : {meilleur_profit} XAF")
            print(f"Utilisation des ressources :")
            print(f"Œufs : {oeufs}/{ressources['oeufs']} ({oeufs/ressources['oeufs']*100:.2f}%)")
            print(f"Fruits : {fruits}/{ressources['fruits']} ({fruits/ressources['fruits']*100:.2f}%)")
            print(f"Sucre : {sucre}/{ressources['sucre']} ({sucre/ressources['sucre']*100:.2f}%)")
            print(f"Emballages : {emballages}/{ressources['emballages']} ({emballages/ressources['emballages']*100:.2f}%)")
            print(f"Temps : {temps}/{ressources['temps']} ({temps/ressources['temps']*100:.2f}%)")
            
            gaspillage = (ressources['oeufs']-oeufs)*125 + (ressources['fruits']-fruits)*500 + (ressources['sucre']-sucre)*650 + (ressources['emballages']-emballages)*325
            print(f"Gaspillage minimisé à : {gaspillage} XAF")
        else:
            print(Fore.RED+"Aucune combinaison valide trouvée."+Style.RESET_ALL)