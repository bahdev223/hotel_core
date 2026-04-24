# hotel_core/reservations/services/salles_service.py
from typing import List, Optional
from decimal import Decimal
from ..modele import SalleEvenement, StatutSalle

_SALLES: List[SalleEvenement] = []

def ajouter_salle(salle: SalleEvenement) -> SalleEvenement:
    """Ajoute une salle"""
    if get_salle(salle.id):
        raise ValueError(f"Salle avec l'ID {salle.id} existe déjà")
    _SALLES.append(salle)
    return salle

def get_salle(salle_id: str) -> Optional[SalleEvenement]:
    """Récupère une salle par son ID"""
    for salle in _SALLES:
        if salle.id == salle_id:
            return salle
    return None

def lister_salles(actif: bool = True) -> List[SalleEvenement]:
    """Liste toutes les salles"""
    return [s for s in _SALLES if s.actif == actif]

def modifier_salle(salle_id: str, **kwargs) -> Optional[SalleEvenement]:
    """Modifie une salle"""
    salle = get_salle(salle_id)
    if not salle:
        return None
    
    for key, value in kwargs.items():
        if hasattr(salle, key):
            setattr(salle, key, value)
    return salle

def supprimer_salle(salle_id: str) -> bool:
    """Supprime une salle (soft delete)"""
    salle = get_salle(salle_id)
    if salle:
        salle.actif = False
        return True
    return False

def changer_statut_salle(salle_id: str, statut: StatutSalle) -> Optional[SalleEvenement]:
    """Change le statut d'une salle"""
    salle = get_salle(salle_id)
    if salle:
        salle.statut = statut
    return salle



