import json

# Demander les données à l'utilisateur
print("📝 SAISIE DES DONNÉES DE PRODUCTION")
print("="*40)

# Ressources disponibles
print("\n--- RESSOURCES DISPONIBLES ---")
oeufs = int(input("Nombre d'œufs disponibles: "))
fruits = int(input("Kg de fruits disponibles: "))
sucre = int(input("Kg de sucre disponibles: "))
emballages = int(input("Nombre d'emballages disponibles: "))
temps = int(input("Temps de production (minutes): "))

# Produits
print("\n--- CARACTÉRISTIQUES DES PRODUITS ---")

# BEO
print("\n📦 BEO (Boisson Énergisante aux Œufs):")
beo_oeufs = int(input("  Œufs par lot: "))
beo_fruits = int(input("  Fruits par lot (kg): "))
beo_sucre = int(input("  Sucre par lot (kg): "))
beo_emballages = int(input("  Emballages par lot: "))
beo_temps = int(input("  Temps par lot (minutes): "))
beo_profit = int(input("  Profit par lot (XAF): "))

# SPA
print("\n📦 SPA (Smoothie Protéiné Avicole):")
spa_oeufs = int(input("  Œufs par lot: "))
spa_fruits = int(input("  Fruits par lot (kg): "))
spa_sucre = int(input("  Sucre par lot (kg): "))
spa_emballages = int(input("  Emballages par lot: "))
spa_temps = int(input("  Temps par lot (minutes): "))
spa_profit = int(input("  Profit par lot (XAF): "))

# LPV
print("\n📦 LPV (Lait de Poule Vitaminé):")
lpv_oeufs = int(input("  Œufs par lot: "))
lpv_fruits = int(input("  Fruits par lot (kg): "))
lpv_sucre = int(input("  Sucre par lot (kg): "))
lpv_emballages = int(input("  Emballages par lot: "))
lpv_temps = int(input("  Temps par lot (minutes): "))
lpv_profit = int(input("  Profit par lot (XAF): "))

# Contraintes
print("\n--- CONTRAINTES ---")
demande_min_beo = int(input("Demande minimale BEO (lots): "))
demande_min_spa = int(input("Demande minimale SPA (lots): "))
demande_min_lpv = int(input("Demande minimale LPV (lots): "))
max_lots = int(input("Maximum total de lots: "))
ratio_max = int(input("Ratio max BEO/SPA (ex: 2): "))

# Créer le dictionnaire avec toutes les données
donnees = {
    "entreprise": "Aviprod Plus",
    "date_saisie": "2025-03-20",
    "ressources_disponibles": {
        "oeufs": oeufs,
        "fruits": fruits,
        "sucre": sucre,
        "emballages": emballages,
        "temps": temps
    },
    "produits": {
        "BEO": {
            "oeufs": beo_oeufs,
            "fruits": beo_fruits,
            "sucre": beo_sucre,
            "emballages": beo_emballages,
            "temps": beo_temps,
            "profit": beo_profit
        },
        "SPA": {
            "oeufs": spa_oeufs,
            "fruits": spa_fruits,
            "sucre": spa_sucre,
            "emballages": spa_emballages,
            "temps": spa_temps,
            "profit": spa_profit
        },
        "LPV": {
            "oeufs": lpv_oeufs,
            "fruits": lpv_fruits,
            "sucre": lpv_sucre,
            "emballages": lpv_emballages,
            "temps": lpv_temps,
            "profit": lpv_profit
        }
    },
    "contraintes": {
        "demande_min": {
            "BEO": demande_min_beo,
            "SPA": demande_min_spa,
            "LPV": demande_min_lpv
        },
        "max_total_lots": max_lots,
        "ratio_max_BEO_SPA": ratio_max
    }
}

# Sauvegarder dans le fichier JSON
with open("production_avicole.json", "w", encoding="utf-8") as fichier:
    json.dump(donnees, fichier, indent=4, ensure_ascii=False)

print("\n✅ Données sauvegardées avec succès dans production_avicole.json !")