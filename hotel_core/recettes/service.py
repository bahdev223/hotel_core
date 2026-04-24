from typing import List, Optional, Dict
from decimal import Decimal
from .modele import Recette, Ingredient, TypeRecette, Unite

_RECETTES: Dict[str, Recette] = {}

def ajouter_recette(recette: Recette) -> Recette:
    """Ajoute une nouvelle recette"""
    if recette.id in _RECETTES:
        raise ValueError(f"Recette {recette.id} existe déjà")
    
    _RECETTES[recette.id] = recette
    return recette

def get_recette(recette_id: str) -> Recette:
    """Récupère une recette par son ID"""
    if recette_id not in _RECETTES:
        raise ValueError(f"Recette {recette_id} introuvable")
    return _RECETTES[recette_id]

def get_recette_by_nom(nom: str) -> Optional[Recette]:
    """Récupère une recette par son nom"""
    for recette in _RECETTES.values():
        if recette.nom.lower() == nom.lower():
            return recette
    return None

def lister_recettes(
    type_recette: Optional[TypeRecette] = None,
    actif: Optional[bool] = None
) -> List[Recette]:
    """Liste les recettes avec filtres"""
    resultats = list(_RECETTES.values())
    
    if type_recette:
        resultats = [r for r in resultats if r.type_recette == type_recette]
    
    if actif is not None:
        resultats = [r for r in resultats if r.actif == actif]
    
    return resultats

def modifier_recette(
    recette_id: str,
    nom: Optional[str] = None,
    prix_vente: Optional[float] = None,
    temps_preparation: Optional[int] = None,
    actif: Optional[bool] = None,
    notes: Optional[str] = None
) -> Recette:
    """Modifie une recette"""
    recette = get_recette(recette_id)
    
    if nom:
        recette.nom = nom
    if prix_vente is not None:
        recette.prix_vente = prix_vente
    if temps_preparation is not None:
        recette.temps_preparation_minutes = temps_preparation
    if actif is not None:
        recette.actif = actif
    if notes:
        recette.notes = notes
    
    return recette

def ajouter_ingredient(
    recette_id: str,
    ingredient: Ingredient
) -> Recette:
    """Ajoute un ingrédient à une recette"""
    recette = get_recette(recette_id)
    recette.ingredients.append(ingredient)
    return recette

def supprimer_ingredient(
    recette_id: str,
    produit_id: str
) -> Recette:
    """Supprime un ingrédient d'une recette"""
    recette = get_recette(recette_id)
    recette.ingredients = [
        i for i in recette.ingredients
        if i.produit_id != produit_id
    ]
    return recette

def calculer_cout_revient(recette_id: str) -> float:
    """Calcule le coût total des ingrédients d'une recette"""
    recette = get_recette(recette_id)
    total = 0.0
    
    for ingredient in recette.ingredients:
        if ingredient.cout_unitaire:
            total += ingredient.quantite * ingredient.cout_unitaire
    
    return total

def calculer_marge(recette_id: str) -> Optional[float]:
    """Calcule la marge (prix vente - coût revient)"""
    recette = get_recette(recette_id)
    
    if recette.prix_vente is None:
        return None
    
    cout = calculer_cout_revient(recette_id)
    return recette.prix_vente - cout

def calculer_marge_pourcentage(recette_id: str) -> Optional[float]:
    """Calcule la marge en pourcentage"""
    recette = get_recette(recette_id)
    
    if recette.prix_vente is None:
        return None
    
    cout = calculer_cout_revient(recette_id)
    if cout == 0:
        return 100.0
    
    return ((recette.prix_vente - cout) / recette.prix_vente) * 100

def supprimer_recette(recette_id: str) -> None:
    """Supprime une recette"""
    if recette_id not in _RECETTES:
        raise ValueError(f"Recette {recette_id} introuvable")
    del _RECETTES[recette_id]

def recettes_par_ingredient(produit_id: str) -> List[Recette]:
    """Trouve toutes les recettes qui utilisent un ingrédient"""
    resultats = []
    
    for recette in _RECETTES.values():
        for ingredient in recette.ingredients:
            if ingredient.produit_id == produit_id:
                resultats.append(recette)
                break
    
    return resultats

def dupliquer_recette(recette_id: str, nouveau_id: str) -> Recette:
    """Duplique une recette avec un nouvel ID"""
    recette_originale = get_recette(recette_id)
    
    nouvelle_recette = Recette(
        id=nouveau_id,
        nom=f"{recette_originale.nom} (copie)",
        type_recette=recette_originale.type_recette,
        ingredients=recette_originale.ingredients.copy(),
        etapes=recette_originale.etapes.copy(),
        prix_vente=recette_originale.prix_vente,
        temps_preparation_minutes=recette_originale.temps_preparation_minutes,
        actif=recette_originale.actif,
        notes=recette_originale.notes
    )
    
    ajouter_recette(nouvelle_recette)
    return nouvelle_recette


