# hotel_core/bar/services/stock_service.py
"""
Service pour les mouvements de stock du bar
"""

from typing import List, Optional, Dict
from decimal import Decimal
from datetime import date, datetime
from ..modele import MouvementStockBar, TypeMouvementBar, RaisonMouvementBar

_MOUVEMENTS_BAR: Dict[str, MouvementStockBar] = {}
_compteur_mouvement = 0


def _generer_id_mouvement() -> str:
    global _compteur_mouvement
    _compteur_mouvement += 1
    return f"MOV-{_compteur_mouvement:04d}"


def entree_stock_bar(
    produit_id: str,
    quantite: Decimal,
    prix_unitaire: Decimal,
    raison: RaisonMouvementBar,
    lot_numero: str = None,
    date_peremption: date = None,
    fournisseur: str = None
) -> MouvementStockBar:
    """Enregistre une entrée de stock"""
    from .produit_service import get_produit_bar
    from .lot_service import ajouter_lot
    
    produit = get_produit_bar(produit_id)
    if not produit:
        raise ValueError(f"Produit {produit_id} introuvable")
    
    lot_id = None
    if lot_numero:
        lot = ajouter_lot(
            produit_id=produit_id,
            numero=lot_numero,
            quantite=quantite,
            date_peremption=date_peremption,
            fournisseur=fournisseur,
            prix_achat=prix_unitaire
        )
        lot_id = lot.id
    else:
        produit.quantite_stock += quantite
        from .produit_service import modifier_produit_bar
        modifier_produit_bar(produit_id, quantite_stock=produit.quantite_stock)
    
    mouvement = MouvementStockBar(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        lot_id=lot_id,
        type_mouvement=TypeMouvementBar.ENTREE,
        quantite=quantite,
        raison=raison,
        utilisateur="SYSTEME"
    )
    _MOUVEMENTS_BAR[mouvement.id] = mouvement
    
    return mouvement


def sortie_stock_bar(
    produit_id: str,
    quantite: Decimal,
    raison: RaisonMouvementBar,
    lot_id: str = None
) -> MouvementStockBar:
    """Enregistre une sortie de stock"""
    from .produit_service import get_produit_bar, modifier_produit_bar
    from .lot_service import retirer_quantite_lot
    
    produit = get_produit_bar(produit_id)
    if not produit:
        raise ValueError(f"Produit {produit_id} introuvable")
    
    if produit.quantite_stock < quantite:
        raise ValueError(f"Stock insuffisant. Disponible: {produit.quantite_stock}")
    
    if lot_id:
        retirer_quantite_lot(lot_id, quantite)
    else:
        produit.quantite_stock -= quantite
        modifier_produit_bar(produit_id, quantite_stock=produit.quantite_stock)
    
    mouvement = MouvementStockBar(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        lot_id=lot_id,
        type_mouvement=TypeMouvementBar.SORTIE,
        quantite=quantite,
        raison=raison,
        utilisateur="SYSTEME"
    )
    _MOUVEMENTS_BAR[mouvement.id] = mouvement
    
    return mouvement


def get_mouvements_produit(produit_id: str, limit: int = 50) -> List[MouvementStockBar]:
    """Liste les mouvements d'un produit"""
    mouvements = [m for m in _MOUVEMENTS_BAR.values() if m.produit_id == produit_id]
    return sorted(mouvements, key=lambda x: x.date_mouvement, reverse=True)[:limit]


def get_mouvements_recents(limit: int = 50) -> List[MouvementStockBar]:
    """Liste les mouvements récents"""
    mouvements = list(_MOUVEMENTS_BAR.values())
    return sorted(mouvements, key=lambda x: x.date_mouvement, reverse=True)[:limit]


def get_mouvement(mouvement_id: str) -> Optional[MouvementStockBar]:
    """Récupère un mouvement par son ID"""
    return _MOUVEMENTS_BAR.get(mouvement_id)


def get_mouvements_par_type(type_mouvement: TypeMouvementBar) -> List[MouvementStockBar]:
    """Liste les mouvements par type"""
    return [m for m in _MOUVEMENTS_BAR.values() if m.type_mouvement == type_mouvement]


def get_mouvements_par_raison(raison: RaisonMouvementBar) -> List[MouvementStockBar]:
    """Liste les mouvements par raison"""
    return [m for m in _MOUVEMENTS_BAR.values() if m.raison == raison]


