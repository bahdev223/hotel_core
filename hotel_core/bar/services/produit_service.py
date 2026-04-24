# hotel_core/bar/services/produit_service.py
from typing import List, Optional, Dict
from decimal import Decimal
from ..modele import ProduitBar, TypeProduitBar

_PRODUITS_BAR: Dict[str, ProduitBar] = {}
_compteur_produit = 0


def _generer_id_produit() -> str:
    global _compteur_produit
    _compteur_produit += 1
    return f"PROD-{_compteur_produit:04d}"


def ajouter_produit_bar(produit: ProduitBar) -> ProduitBar:
    if produit.id in _PRODUITS_BAR:
        raise ValueError(f"Produit {produit.id} existe déjà")
    _PRODUITS_BAR[produit.id] = produit
    return produit


def get_produit_bar(produit_id: str) -> Optional[ProduitBar]:
    return _PRODUITS_BAR.get(produit_id)


def get_produit_bar_by_code(code: str) -> Optional[ProduitBar]:
    for produit in _PRODUITS_BAR.values():
        if produit.code == code:
            return produit
    return None


def lister_produits_bar(type_produit: Optional[TypeProduitBar] = None, actif: Optional[bool] = None) -> List[ProduitBar]:
    resultats = list(_PRODUITS_BAR.values())
    if type_produit:
        resultats = [p for p in resultats if p.type_produit == type_produit]
    if actif is not None:
        resultats = [p for p in resultats if p.actif == actif]
    return sorted(resultats, key=lambda x: (x.ordre, x.nom))


def modifier_produit_bar(produit_id: str, nom: str = None, prix: Decimal = None,
                         seuil_alerte: Decimal = None, actif: bool = None) -> ProduitBar:
    produit = get_produit_bar(produit_id)
    if not produit:
        raise ValueError(f"Produit {produit_id} introuvable")
    if nom:
        produit.nom = nom
    if prix is not None:
        produit.prix = prix
    if seuil_alerte is not None:
        produit.seuil_alerte = seuil_alerte
    if actif is not None:
        produit.actif = actif
    return produit


def supprimer_produit_bar(produit_id: str) -> bool:
    if produit_id in _PRODUITS_BAR:
        del _PRODUITS_BAR[produit_id]
        return True
    return False


def produits_en_alerte_bar() -> List[ProduitBar]:
    return [p for p in _PRODUITS_BAR.values() if p.est_en_alerte and p.actif]


def produits_en_rupture_bar() -> List[ProduitBar]:
    return [p for p in _PRODUITS_BAR.values() if p.est_en_rupture and p.actif]
