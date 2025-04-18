import random
import pandas as pd
from datetime import datetime, timedelta

# Générer un catalogue de produits
categories = ['Électronique', 'Vêtements', 'Maison', 'Sports', 'Livres']
produits = [
    {'Produit ID': i, 'Nom': f'Produit {i}', 'Catégorie': random.choice(
        categories), 'Prix': round(random.uniform(5, 500), 2)}
    for i in range(1, 51)
]
catalogue_df = pd.DataFrame(produits)

# Générer un historique des ventes sur une année
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 1, 1)
date_range = [start_date + timedelta(days=i)
              for i in range((end_date - start_date).days)]

ventes = []
for _ in range(1000):  # Générer 1000 transactions
    vente_date = random.choice(date_range)
    vente_heure = timedelta(hours=random.randint(
        0, 23), minutes=random.randint(0, 59), seconds=random.randint(0, 59))
    vente_timestamp = vente_date + vente_heure
    produit = random.choice(produits)
    quantite = random.randint(1, 3)
    montant = round(quantite * produit['Prix'], 2)
    ventes.append({
        'Commande ID': random.randint(100000, 999999),
        'Date et Heure de Vente': vente_timestamp.strftime('%Y-%m-%d %H:%M:%S'),
        'Produit ID': produit['Produit ID'],
        'Quantité Vendue': quantite,
        'Montant': montant
    })

ventes_df = pd.DataFrame(ventes)

# Exporter en CSV
catalogue_df.to_csv('catalogue_produits.csv', index=False)
ventes_df.to_csv('historique_ventes.csv', index=False)
