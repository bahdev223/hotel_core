from typing import List, Optional
from .modele import Chambre, StatutChambre

# Stockage temporaire (comme ta compta utilise mémoire au début)
_CHAMBRES: List[Chambre] = []

def ajouter_chambre(chambre: Chambre) -> None:
    """Ajoute une chambre au catalogue"""
    _CHAMBRES.append(chambre)

def get_chambre(numero: str) -> Chambre:
    """Récupère une chambre par son numéro"""
    for chambre in _CHAMBRES:
        if chambre.numero == numero:
            return chambre
    raise ValueError(f"Chambre {numero} introuvable")

def lister_chambres(statut: Optional[StatutChambre] = None) -> List[Chambre]:
    """Liste toutes les chambres, filtre par statut si précisé"""
    if statut:
        return [c for c in _CHAMBRES if c.statut == statut]
    return _CHAMBRES.copy()

def changer_statut(numero: str, nouveau_statut: StatutChambre) -> Chambre:
    """Change le statut d'une chambre"""
    chambre = get_chambre(numero)
    chambre.statut = nouveau_statut
    return chambre

# hotel_core/chambres/service.py (ajouter à la fin)

def supprimer_chambre(numero: str) -> None:
    """Supprime une chambre"""
    chambre = get_chambre(numero)
    _CHAMBRES.remove(chambre)
    
    