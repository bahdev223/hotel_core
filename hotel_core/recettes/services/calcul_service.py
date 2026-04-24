# hotel_core/recettes/services/calcul_service.py
from typing import List, Dict, Optional
from ..modele import Recette, Ingredient
from .recette_service import get_recette, lister_recettes


def calculer_cout_revient(recette_id: str, prix_ingredients: Optional[Dict[str, float]] = None) -> float:
    """
    Calcule le coût de revient d'une recette
    
    Args:
        recette_id: ID de la recette
        prix_ingredients: Dictionnaire {produit_id: prix_unitaire} (optionnel)
                         Si None, utilise le cout_unitaire des ingrédients
    """
    recette = get_recette(recette_id)
    if not recette:
        return 0.0
    
    total = 0.0
    for ingredient in recette.ingredients:
        if prix_ingredients and ingredient.produit_id in prix_ingredients:
            prix = prix_ingredients[ingredient.produit_id]
        elif ingredient.cout_unitaire:
            prix = ingredient.cout_unitaire
        else:
            prix = 0.0
        
        total += ingredient.quantite * prix
    
    return total


def calculer_marge(recette_id: str, cout: Optional[float] = None) -> Optional[float]:
    """Calcule la marge (prix vente - coût)"""
    recette = get_recette(recette_id)
    if not recette or recette.prix_vente is None:
        return None
    
    if cout is None:
        cout = calculer_cout_revient(recette_id)
    
    return recette.prix_vente - cout


def calculer_marge_pourcentage(recette_id: str, cout: Optional[float] = None) -> Optional[float]:
    """Calcule la marge en pourcentage"""
    recette = get_recette(recette_id)
    if not recette or recette.prix_vente is None or recette.prix_vente <= 0:
        return None
    
    if cout is None:
        cout = calculer_cout_revient(recette_id)
    
    return ((recette.prix_vente - cout) / recette.prix_vente) * 100


def recettes_par_ingredient(produit_id: str) -> List[Recette]:
    """Trouve toutes les recettes qui utilisent un ingrédient"""
    resultats = []
    for recette in lister_recettes():
        for ingredient in recette.ingredients:
            if ingredient.produit_id == produit_id:
                resultats.append(recette)
                break
    return resultats


def production_possible(recette_id: str, stock_disponible: Dict[str, float]) -> int:
    """
    Calcule le nombre de portions possibles avec le stock disponible
    
    Args:
        recette_id: ID de la recette
        stock_disponible: Dictionnaire {produit_id: quantite_disponible}
    
    Returns:
        Nombre de portions possibles
    """
    recette = get_recette(recette_id)
    if not recette or not recette.ingredients:
        return 0
    
    possible = []
    for ingredient in recette.ingredients:
        stock = stock_disponible.get(ingredient.produit_id, 0)
        possible.append(int(stock // ingredient.quantite))
    
    return min(possible) if possible else 0


def prix_vente_conseille(recette_id: str, marge_souhaitee: float = 30) -> float:
    """
    Calcule le prix de vente conseillé pour une marge donnée
    
    Args:
        recette_id: ID de la recette
        marge_souhaitee: Marge souhaitée en pourcentage (défaut: 30%)
    """
    cout = calculer_cout_revient(recette_id)
    if cout <= 0:
        return 0.0
    
    return cout / (1 - (marge_souhaitee / 100))


