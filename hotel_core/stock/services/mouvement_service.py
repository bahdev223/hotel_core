# hotel_core/stock/services/mouvement_service.py
from typing import List, Optional
from datetime import datetime
from ..modele import Produit, MouvementStock, TypeMouvement, StatutProduit, RaisonMouvement


_MOUVEMENTS: List[MouvementStock] = []
_compteur_mouvements = 0


def _generer_id_mouvement() -> str:
    global _compteur_mouvements
    _compteur_mouvements += 1
    return f"MOV-{_compteur_mouvements:04d}"


def _verifier_seuil_alerte(produit: Produit):
    """Vérifie si le produit atteint le seuil d'alerte"""
    if produit.quantite_stock <= 0:
        produit.statut = StatutProduit.EPUISE
    elif produit.quantite_stock <= produit.seuil_alerte:
        produit.statut = StatutProduit.RUPTURE
    else:
        produit.statut = StatutProduit.ACTIF


def entree_stock(
    produit_id: str,
    quantite: float,
    prix_unitaire: float,
    raison: RaisonMouvement,
    reference: Optional[str] = None,
    utilisateur: Optional[str] = None
) -> MouvementStock:
    """Ajoute du stock (achat, réception)"""
    from .produit_service import get_produit
    
    produit = get_produit(produit_id)
    
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    
    mouvement = MouvementStock(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        type_mouvement=TypeMouvement.ENTREE,
        quantite=quantite,
        prix_unitaire=prix_unitaire,
        montant=quantite * prix_unitaire,
        raison=raison,
        reference=reference,
        utilisateur=utilisateur
    )
    
    # Mettre à jour le stock et le prix moyen
    nouvelle_quantite = produit.quantite_stock + quantite
    nouveau_prix_moyen = (
        (produit.quantite_stock * produit.prix_achat) + (quantite * prix_unitaire)
    ) / nouvelle_quantite if nouvelle_quantite > 0 else 0
    
    produit.quantite_stock = nouvelle_quantite
    produit.prix_achat = nouveau_prix_moyen
    
    if produit.statut in [StatutProduit.RUPTURE, StatutProduit.EPUISE]:
        produit.statut = StatutProduit.ACTIF
    
    _MOUVEMENTS.append(mouvement)
    _verifier_seuil_alerte(produit)
    
    return mouvement


def sortie_stock(
    produit_id: str,
    quantite: float,
    raison: RaisonMouvement,
    reference: Optional[str] = None,
    utilisateur: Optional[str] = None
) -> MouvementStock:
    """Sort du stock (consommation, vente)"""
    from .produit_service import get_produit
    
    produit = get_produit(produit_id)
    
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    
    if produit.quantite_stock < quantite:
        raise ValueError(f"Stock insuffisant. Disponible: {produit.quantite_stock} {produit.unite}")
    
    mouvement = MouvementStock(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        type_mouvement=TypeMouvement.SORTIE,
        quantite=quantite,
        prix_unitaire=produit.prix_achat,
        montant=quantite * produit.prix_achat,
        raison=raison,
        reference=reference,
        utilisateur=utilisateur
    )
    
    produit.quantite_stock -= quantite
    _MOUVEMENTS.append(mouvement)
    _verifier_seuil_alerte(produit)
    
    return mouvement


def ajuster_stock(
    produit_id: str,
    nouvelle_quantite: float,
    raison: RaisonMouvement,
    utilisateur: Optional[str] = None
) -> MouvementStock:
    """Ajuste le stock (inventaire)"""
    from .produit_service import get_produit
    
    produit = get_produit(produit_id)
    difference = nouvelle_quantite - produit.quantite_stock
    
    if difference > 0:
        return entree_stock(produit_id, difference, produit.prix_achat, raison, utilisateur=utilisateur)
    elif difference < 0:
        return sortie_stock(produit_id, abs(difference), raison, utilisateur=utilisateur)
    else:
        raise ValueError("La nouvelle quantité est identique à l'ancienne")


def get_stock_produit(produit_id: str) -> float:
    """Retourne la quantité en stock d'un produit"""
    from .produit_service import get_produit
    produit = get_produit(produit_id)
    return produit.quantite_stock


def get_valeur_stock() -> float:
    """Calcule la valeur totale du stock"""
    from .produit_service import lister_produits
    total = 0.0
    for produit in lister_produits():
        if produit.statut == StatutProduit.ACTIF:
            total += produit.quantite_stock * produit.prix_achat
    return total


def produits_en_rupture() -> list:
    """Liste les produits en rupture ou en alerte"""
    from .produit_service import lister_produits
    return [p for p in lister_produits() if p.quantite_stock <= p.seuil_alerte]


def mouvements_produit(
    produit_id: str,
    debut: Optional[datetime] = None,
    fin: Optional[datetime] = None
) -> List[MouvementStock]:
    """Liste les mouvements d'un produit sur une période"""
    mouvements = [m for m in _MOUVEMENTS if m.produit_id == produit_id]
    
    if debut:
        mouvements = [m for m in mouvements if m.date_mouvement >= debut]
    if fin:
        mouvements = [m for m in mouvements if m.date_mouvement <= fin]
    
    return sorted(mouvements, key=lambda x: x.date_mouvement, reverse=True)


