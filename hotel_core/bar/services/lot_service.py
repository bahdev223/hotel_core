# hotel_core/bar/services/lot_service.py
from typing import List, Optional, Dict
from datetime import date, timedelta
from decimal import Decimal
from ..modele import LotBar

_LOTS: Dict[str, LotBar] = {}
_compteur_lot = 0


def _generer_id_lot() -> str:
    global _compteur_lot
    _compteur_lot += 1
    return f"LOT-{_compteur_lot:04d}"


def ajouter_lot(produit_id: str, numero: str, quantite: Decimal,
                date_peremption: date = None, fournisseur: str = None,
                prix_achat: Decimal = None) -> LotBar:
    lot = LotBar(
        id=_generer_id_lot(),
        produit_id=produit_id,
        numero=numero,
        quantite=quantite,
        date_peremption=date_peremption,
        fournisseur=fournisseur,
        prix_achat=prix_achat
    )
    _LOTS[lot.id] = lot
    return lot


def get_lot(lot_id: str) -> Optional[LotBar]:
    return _LOTS.get(lot_id)


def get_lots_by_produit(produit_id: str) -> List[LotBar]:
    return [l for l in _LOTS.values() if l.produit_id == produit_id and l.actif]


def get_lots(actif: bool = True) -> List[LotBar]:
    return [l for l in _LOTS.values() if l.actif == actif]


def retirer_quantite_lot(lot_id: str, quantite: Decimal) -> bool:
    lot = get_lot(lot_id)
    if not lot or lot.quantite < quantite:
        return False
    lot.quantite -= quantite
    return True


def lots_perimes() -> List[LotBar]:
    return [l for l in _LOTS.values() if l.est_perime and l.actif]


def lots_expiration_proche(jours: int = 30) -> List[LotBar]:
    return [l for l in _LOTS.values() if l.expire_bientot(jours) and l.actif]

