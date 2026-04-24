# hotel_core/reservations/services/options_service.py
from typing import List, Optional
from decimal import Decimal
from ..modele import OptionEvenement

_OPTIONS: List[OptionEvenement] = []

def ajouter_option(option: OptionEvenement) -> OptionEvenement:
    """Ajoute une option"""
    if get_option(option.id):
        raise ValueError(f"Option avec l'ID {option.id} existe déjà")
    _OPTIONS.append(option)
    return option

def get_option(option_id: str) -> Optional[OptionEvenement]:
    """Récupère une option par son ID"""
    for option in _OPTIONS:
        if option.id == option_id:
            return option
    return None

def lister_options(actif: bool = True, categorie: str = None) -> List[OptionEvenement]:
    """Liste les options avec filtres"""
    resultats = [o for o in _OPTIONS if o.actif == actif]
    if categorie:
        resultats = [o for o in resultats if o.categorie == categorie]
    return resultats

def modifier_option(option_id: str, **kwargs) -> Optional[OptionEvenement]:
    """Modifie une option"""
    option = get_option(option_id)
    if not option:
        return None
    
    for key, value in kwargs.items():
        if hasattr(option, key):
            setattr(option, key, value)
    return option

def supprimer_option(option_id: str) -> bool:
    """Supprime une option (soft delete)"""
    option = get_option(option_id)
    if option:
        option.actif = False
        return True
    return False

