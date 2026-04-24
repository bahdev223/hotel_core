# hotel_core/menu/__init__.py
"""
Module Menu - Ce que le client voit (POS)
C'est le point d'entrée pour les commandes
"""

from .modele import (
    MenuItem,
    TypeMenu,
    CategorieMenu
)

from .service import (
    ajouter_menu_item,
    get_menu_item,
    get_menu_item_by_code,
    get_menu_items,
    get_menu_items_by_categorie,
    get_menu_items_by_type,
    modifier_menu_item,
    supprimer_menu_item,
    activer_menu_item,
    desactiver_menu_item,
    menu_items_actifs,
    ajouter_categorie,
    get_categories
)

__all__ = [
    # Modèles
    "MenuItem",
    "TypeMenu",
    "CategorieMenu",
    
    # Services Menu
    "ajouter_menu_item",
    "get_menu_item",
    "get_menu_item_by_code",
    "get_menu_items",
    "get_menu_items_by_categorie",
    "get_menu_items_by_type",
    "modifier_menu_item",
    "supprimer_menu_item",
    "activer_menu_item",
    "desactiver_menu_item",
    "menu_items_actifs",
    
    # Services Catégories
    "ajouter_categorie",
    "get_categories"
]

