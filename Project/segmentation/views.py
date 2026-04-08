from django.shortcuts import render
import pickle
import numpy as np
from pathlib import Path

# Chemin vers les modèles ML
from pathlib import Path

# manage.py est à la racine, remonte depuis views.py
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Charge les modèles ML
with open(BASE_DIR / 'model' / 'kmeans_model.pkl', 'rb') as f:
    kmeans = pickle.load(f)

with open(BASE_DIR / 'model' / 'scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

CLUSTER_INFO = {
    0: {
        'name': 'Average Customers',
        'description': 'Clients moyens avec revenus et dépenses modérés.',
        'strategy': 'Promotions standards et points de fidélité.',
        'icon': '👥',
        'color': '#4ECDC4'
    },
    1: {
        'name': 'High Income, Low Spenders',
        'description': 'Clients riches mais prudents dans leurs dépenses.',
        'strategy': 'Offres premium exclusives et deals ciblés.',
        'icon': '💼',
        'color': '#45B7D1'
    },
    2: {
        'name': 'Low Income, Low Spenders',
        'description': 'Clients avec budget limité et dépenses faibles.',
        'strategy': 'Campagnes de réduction et produits essentiels.',
        'icon': '💰',
        'color': '#96CEB4'
    },
    3: {
        'name': 'Low Income, High Spenders',
        'description': 'Acheteurs impulsifs qui dépensent plus que leur revenu.',
        'strategy': 'Plans de paiement et bundles abordables.',
        'icon': '🛒',
        'color': '#FFEAA7'
    },
    4: {
        'name': 'High Income, High Spenders',
        'description': 'Clients premium — votre segment le plus précieux.',
        'strategy': 'Programmes VIP, produits luxe, accès anticipé.',
        'icon': '⭐',
        'color': '#FF6B6B'
    },
}

def index(request):
    result = None
    error  = None

    if request.method == 'POST':
        try:
            annual_income  = float(request.POST.get('annual_income'))
            spending_score = float(request.POST.get('spending_score'))

            if not (1 <= spending_score <= 100):
                error = "Spending Score doit être entre 1 et 100."
            elif annual_income < 0:
                error = "Le revenu annuel doit être positif."
            else:
                input_scaled = scaler.transform([[annual_income, spending_score]])
                cluster      = int(kmeans.predict(input_scaled)[0])
                result = {
                    'cluster':        cluster,
                    'annual_income':  annual_income,
                    'spending_score': spending_score,
                    **CLUSTER_INFO[cluster]
                }

        except ValueError:
            error = "Veuillez entrer des valeurs numériques valides."

    return render(request, 'index.html', {'result': result, 'error': error})