# hotel_core/production/__init__.py
"""
Module Production - Gère la production en cuisine et la consommation des stocks
C'est le SEUL module qui peut consommer le stock
"""

from .modele import (
    Preparation,
    PosteCuisine,
    StatutPreparation,
    ProductionLog
)

from .service import (
    creer_preparations,
    get_preparations,
    get_preparation,
    get_preparations_by_commande,
    get_preparations_by_poste,
    get_preparations_en_attente,
    commencer_preparation,
    terminer_preparation,
    annuler_preparation,
    production_possible,
    statistiques_production
)

__all__ = [
    # Modèles
    "Preparation",
    "PosteCuisine",
    "StatutPreparation",
    "ProductionLog",
    
    # Services
    "creer_preparations",
    "get_preparations",
    "get_preparation",
    "get_preparations_by_commande",
    "get_preparations_by_poste",
    "get_preparations_en_attente",
    "commencer_preparation",
    "terminer_preparation",
    "annuler_preparation",
    "production_possible",
    "statistiques_production"
]