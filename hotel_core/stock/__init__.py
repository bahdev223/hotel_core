# hotel_core/stock/__init__.py
from .modele import (
    Produit, MouvementStock, Inventaire, LigneInventaire,
    Unite, TypeMouvement, StatutProduit, RaisonMouvement
)
from .services import (
    ajouter_produit, get_produit, get_produit_by_nom,
    lister_produits, modifier_produit, supprimer_produit,
    entree_stock, sortie_stock, ajuster_stock,
    get_stock_produit, get_valeur_stock, produits_en_rupture,
    mouvements_produit,
    creer_inventaire, ajouter_ligne_inventaire, valider_inventaire,
    rapport_mouvements_journaliers
)

__all__ = [
    # Modèles
    "Produit", "MouvementStock", "Inventaire", "LigneInventaire",
    "Unite", "TypeMouvement", "StatutProduit", "RaisonMouvement",
    # Services Produit
    "ajouter_produit", "get_produit", "get_produit_by_nom",
    "lister_produits", "modifier_produit", "supprimer_produit",
    # Services Mouvement
    "entree_stock", "sortie_stock", "ajuster_stock",
    "get_stock_produit", "get_valeur_stock", "produits_en_rupture",
    "mouvements_produit",
    # Services Inventaire
    "creer_inventaire", "ajouter_ligne_inventaire", "valider_inventaire",
    # Services Rapport
    "rapport_mouvements_journaliers"
]

