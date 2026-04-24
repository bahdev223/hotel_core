# hotel_core/stock/services/__init__.py
from .produit_service import (
    ajouter_produit, get_produit, get_produit_by_nom,
    lister_produits, modifier_produit, supprimer_produit
)
from .mouvement_service import (
    entree_stock, sortie_stock, ajuster_stock,
    get_stock_produit, get_valeur_stock, produits_en_rupture,
    mouvements_produit
)
from .inventaire_service import (
    creer_inventaire, ajouter_ligne_inventaire,
    valider_inventaire, get_inventaire
)
from .rapport_service import (
    rapport_mouvements_journaliers,
    rapport_rotation_stock,
    rapport_valeur_stock
)

__all__ = [
    # Produit
    "ajouter_produit", "get_produit", "get_produit_by_nom",
    "lister_produits", "modifier_produit", "supprimer_produit",
    # Mouvement
    "entree_stock", "sortie_stock", "ajuster_stock",
    "get_stock_produit", "get_valeur_stock", "produits_en_rupture",
    "mouvements_produit",
    # Inventaire
    "creer_inventaire", "ajouter_ligne_inventaire",
    "valider_inventaire", "get_inventaire",
    # Rapport
    "rapport_mouvements_journaliers", "rapport_rotation_stock",
    "rapport_valeur_stock"
]

