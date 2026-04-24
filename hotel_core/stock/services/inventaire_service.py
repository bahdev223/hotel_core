# hotel_core/stock/services/inventaire_service.py
from typing import List, Optional, Dict
from datetime import datetime
from ..modele import Inventaire, LigneInventaire
from .mouvement_service import ajuster_stock
from .produit_service import get_produit


_INVENTAIRES: Dict[str, Inventaire] = {}


def creer_inventaire(id_inventaire: str, responsable: str = None) -> Inventaire:
    """Crée un nouvel inventaire"""
    if id_inventaire in _INVENTAIRES:
        raise ValueError(f"Inventaire {id_inventaire} existe déjà")
    
    inventaire = Inventaire(
        id=id_inventaire,
        responsable=responsable
    )
    _INVENTAIRES[id_inventaire] = inventaire
    return inventaire


def ajouter_ligne_inventaire(
    inventaire_id: str,
    produit_id: str,
    quantite_reelle: float
) -> Inventaire:
    """Ajoute une ligne à l'inventaire"""
    inventaire = _INVENTAIRES.get(inventaire_id)
    if not inventaire:
        raise ValueError(f"Inventaire {inventaire_id} introuvable")
    
    if inventaire.statut != "BROUILLON":
        raise ValueError("L'inventaire n'est plus modifiable")
    
    produit = get_produit(produit_id)
    ligne = LigneInventaire(
        produit_id=produit_id,
        quantite_theorique=produit.quantite_stock,
        quantite_reelle=quantite_reelle
    )
    inventaire.lignes.append(ligne)
    
    return inventaire


def valider_inventaire(inventaire_id: str, utilisateur: str = None) -> Inventaire:
    """Valide l'inventaire et ajuste les stocks"""
    inventaire = _INVENTAIRES.get(inventaire_id)
    if not inventaire:
        raise ValueError(f"Inventaire {inventaire_id} introuvable")
    
    if inventaire.statut != "BROUILLON":
        raise ValueError("L'inventaire n'est plus modifiable")
    
    for ligne in inventaire.lignes:
        if ligne.ecart != 0:
            ajuster_stock(
                produit_id=ligne.produit_id,
                nouvelle_quantite=ligne.quantite_reelle,
                raison="INVENTAIRE",
                utilisateur=utilisateur
            )
    
    inventaire.statut = "VALIDE"
    return inventaire


def get_inventaire(inventaire_id: str) -> Optional[Inventaire]:
    """Récupère un inventaire"""
    return _INVENTAIRES.get(inventaire_id)

