# hotel_core/stock/services/produit_service.py
from typing import List, Optional, Dict
from ..modele import Produit, StatutProduit


_PRODUITS: Dict[str, Produit] = {}


def ajouter_produit(produit: Produit) -> Produit:
    """Ajoute un nouveau produit"""
    if produit.id in _PRODUITS:
        raise ValueError(f"Produit {produit.id} existe déjà")
    _PRODUITS[produit.id] = produit
    return produit


def get_produit(produit_id: str) -> Produit:
    """Récupère un produit par son ID"""
    if produit_id not in _PRODUITS:
        raise ValueError(f"Produit {produit_id} introuvable")
    return _PRODUITS[produit_id]


def get_produit_by_nom(nom: str) -> Optional[Produit]:
    """Récupère un produit par son nom"""
    for produit in _PRODUITS.values():
        if produit.nom.lower() == nom.lower():
            return produit
    return None


def lister_produits(
    categorie: Optional[str] = None,
    statut: Optional[StatutProduit] = None
) -> List[Produit]:
    """Liste les produits avec filtres"""
    resultats = list(_PRODUITS.values())
    
    if categorie:
        resultats = [p for p in resultats if p.categorie.lower() == categorie.lower()]
    if statut:
        resultats = [p for p in resultats if p.statut == statut]
    
    return resultats


def modifier_produit(
    produit_id: str,
    nom: Optional[str] = None,
    prix_achat: Optional[float] = None,
    prix_vente: Optional[float] = None,
    seuil_alerte: Optional[float] = None,
    emplacement: Optional[str] = None,
    fournisseur: Optional[str] = None
) -> Produit:
    """Modifie un produit"""
    produit = get_produit(produit_id)
    
    if nom:
        produit.nom = nom
    if prix_achat is not None:
        produit.prix_achat = prix_achat
    if prix_vente is not None:
        produit.prix_vente = prix_vente
    if seuil_alerte is not None:
        produit.seuil_alerte = seuil_alerte
    if emplacement is not None:
        produit.emplacement = emplacement
    if fournisseur is not None:
        produit.fournisseur = fournisseur
    
    from .mouvement_service import _verifier_seuil_alerte
    _verifier_seuil_alerte(produit)
    return produit


def supprimer_produit(produit_id: str) -> None:
    """Supprime un produit (désactive seulement)"""
    produit = get_produit(produit_id)
    produit.statut = StatutProduit.INACTIF
    
    