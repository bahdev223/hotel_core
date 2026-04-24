# hotel_core/recettes/services/__init__.py
from .recette_service import (
    ajouter_recette, get_recette, get_recette_by_nom,
    lister_recettes, modifier_recette, supprimer_recette,
    ajouter_ingredient, supprimer_ingredient, dupliquer_recette
)
from .calcul_service import (
    calculer_cout_revient, calculer_marge, calculer_marge_pourcentage,
    recettes_par_ingredient, production_possible
)

__all__ = [
    # Recette CRUD
    "ajouter_recette", "get_recette", "get_recette_by_nom",
    "lister_recettes", "modifier_recette", "supprimer_recette",
    "ajouter_ingredient", "supprimer_ingredient", "dupliquer_recette",
    # Calculs
    "calculer_cout_revient", "calculer_marge", "calculer_marge_pourcentage",
    "recettes_par_ingredient", "production_possible"
]