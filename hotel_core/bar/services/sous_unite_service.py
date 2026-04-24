# hotel_core/bar/services/sous_unite_service.py
"""
Service pour les sous-unités du bar (caisse, pack, etc.)
"""

from typing import List, Optional, Dict
from decimal import Decimal
from ..modele import SousUniteBar, ProduitBar

_SOUS_UNITES: Dict[str, SousUniteBar] = {}
_compteur_sous_unite = 0


def _generer_id_sous_unite() -> str:
    global _compteur_sous_unite
    _compteur_sous_unite += 1
    return f"SU-{_compteur_sous_unite:04d}"


def ajouter_sous_unite(produit_id: str, nom: str, facteur: Decimal, prix: Decimal = None) -> SousUniteBar:
    """Ajoute une sous-unité à un produit"""
    from .produit_service import get_produit_bar
    
    produit = get_produit_bar(produit_id)
    if not produit:
        raise ValueError(f"Produit {produit_id} introuvable")
    
    sous_unite = SousUniteBar(
        id=_generer_id_sous_unite(),
        produit_id=produit_id,
        nom=nom,
        facteur=facteur,
        prix=prix
    )
    _SOUS_UNITES[sous_unite.id] = sous_unite
    return sous_unite


def get_sous_unites(produit_id: str) -> List[SousUniteBar]:
    """Récupère toutes les sous-unités d'un produit"""
    return [su for su in _SOUS_UNITES.values() if su.produit_id == produit_id and su.actif]


def get_sous_unite(sous_unite_id: str) -> Optional[SousUniteBar]:
    """Récupère une sous-unité par son ID"""
    return _SOUS_UNITES.get(sous_unite_id)


def modifier_sous_unite(sous_unite_id: str, nom: str = None, facteur: Decimal = None, 
                        prix: Decimal = None, actif: bool = None) -> Optional[SousUniteBar]:
    """Modifie une sous-unité"""
    sous_unite = get_sous_unite(sous_unite_id)
    if not sous_unite:
        return None
    
    if nom:
        sous_unite.nom = nom
    if facteur is not None:
        sous_unite.facteur = facteur
    if prix is not None:
        sous_unite.prix = prix
    if actif is not None:
        sous_unite.actif = actif
    
    return sous_unite


def supprimer_sous_unite(sous_unite_id: str) -> bool:
    """Supprime une sous-unité"""
    if sous_unite_id in _SOUS_UNITES:
        del _SOUS_UNITES[sous_unite_id]
        return True
    return False


def get_prix_sous_unite(sous_unite_id: str, produit_prix: Decimal) -> Decimal:
    """Calcule le prix réel d'une sous-unité"""
    sous_unite = get_sous_unite(sous_unite_id)
    if not sous_unite:
        return produit_prix
    
    if sous_unite.prix and sous_unite.prix > 0:
        return sous_unite.prix
    return produit_prix * sous_unite.facteur

