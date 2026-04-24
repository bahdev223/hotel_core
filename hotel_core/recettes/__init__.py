# hotel_core/recettes/__init__.py
from .modele import (
    Recette, Ingredient, EtapePreparation,
    Unite, TypeRecette
)
from .services import (
    ajouter_recette, get_recette, get_recette_by_nom,
    lister_recettes, modifier_recette, supprimer_recette,
    ajouter_ingredient, supprimer_ingredient, dupliquer_recette,
    calculer_cout_revient, calculer_marge, calculer_marge_pourcentage,
    recettes_par_ingredient, production_possible
)

__all__ = [
    # Modèles
    "Recette", "Ingredient", "EtapePreparation",
    "Unite", "TypeRecette",
    # Services CRUD
    "ajouter_recette", "get_recette", "get_recette_by_nom",
    "lister_recettes", "modifier_recette", "supprimer_recette",
    "ajouter_ingredient", "supprimer_ingredient", "dupliquer_recette",
    # Services calculs
    "calculer_cout_revient", "calculer_marge", "calculer_marge_pourcentage",
    "recettes_par_ingredient", "production_possible"
]


