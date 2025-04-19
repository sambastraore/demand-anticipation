# data_simulator.py
from datetime import timedelta, date
from random import randint, choice

def simulate_data():
    today = date.today()
    start_date = today - timedelta(days=30)
    products = ["Produit A", "Produit B", "Produit C", "Produit D", "Produit E", "Produit F", "Produit G", "Produit H", "Produit I", "Produit J", "Produit K", "Produit L", "Produit M", "Produit N", "Produit O", "Produit P", "Produit Q", "Produit R", "Produit S", "Produit T"]
    data = []

    for product in products:
        current_val = randint(80, 120)

        # Données réelles : 30 jours dans le passé jusqu'à aujourd'hui
        for i in range(31):  # 30 jours + aujourd'hui
            d = start_date + timedelta(days=i)
            current_val += choice([-3, -2, -1, 0, 1, 2, 3])
            data.append((product, d, current_val))

        # Données prédites : 30 jours dans le futur
        for i in range(1, 31):
            d = today + timedelta(days=i)
            current_val += choice([-2, -1, 0, 1, 2])
            data.append((product, d, current_val))

    return data
