from typing import List, Optional, Dict
from datetime import datetime, timedelta
from .modele import Produit, MouvementStock, TypeMouvement, StatutProduit, Unite

_PRODUITS: Dict[str, Produit] = {}
_MOUVEMENTS: List[MouvementStock] = []

# ========== GESTION PRODUITS ==========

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
    
    _verifier_seuil_alerte(produit)
    return produit

def supprimer_produit(produit_id: str) -> None:
    """Supprime un produit (désactive seulement)"""
    produit = get_produit(produit_id)
    produit.statut = StatutProduit.INACTIF

# ========== GESTION STOCK ==========

def entree_stock(
    produit_id: str,
    quantite: float,
    raison: str,
    reference: Optional[str] = None,
    utilisateur: Optional[str] = None
) -> MouvementStock:
    """Ajoute du stock (achat, réception)"""
    produit = get_produit(produit_id)
    
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    
    mouvement = MouvementStock(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        type_mouvement=TypeMouvement.ENTREE,
        quantite=quantite,
        raison=raison,
        reference=reference,
        utilisateur=utilisateur
    )
    
    # Mettre à jour le stock
    produit.quantite_stock += quantite
    
    # Réactiver le produit si nécessaire
    if produit.statut in [StatutProduit.RUPTURE, StatutProduit.EPUISE]:
        produit.statut = StatutProduit.ACTIF
    
    _MOUVEMENTS.append(mouvement)
    _verifier_seuil_alerte(produit)
    
    return mouvement

def sortie_stock(
    produit_id: str,
    quantite: float,
    raison: str,
    reference: Optional[str] = None,
    utilisateur: Optional[str] = None
) -> MouvementStock:
    """Sort du stock (consommation, vente)"""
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
        raison=raison,
        reference=reference,
        utilisateur=utilisateur
    )
    
    # Mettre à jour le stock
    produit.quantite_stock -= quantite
    
    _MOUVEMENTS.append(mouvement)
    _verifier_seuil_alerte(produit)
    
    return mouvement

def ajuster_stock(
    produit_id: str,
    nouvelle_quantite: float,
    raison: str,
    utilisateur: Optional[str] = None
) -> MouvementStock:
    """Ajuste le stock (inventaire)"""
    produit = get_produit(produit_id)
    
    ancienne_quantite = produit.quantite_stock
    difference = nouvelle_quantite - ancienne_quantite
    
    if difference > 0:
        return entree_stock(produit_id, difference, raison, utilisateur=utilisateur)
    elif difference < 0:
        return sortie_stock(produit_id, abs(difference), raison, utilisateur=utilisateur)
    else:
        raise ValueError("La nouvelle quantité est identique à l'ancienne")

# ========== CONSULTATION ==========

def get_stock_produit(produit_id: str) -> float:
    """Retourne la quantité en stock d'un produit"""
    produit = get_produit(produit_id)
    return produit.quantite_stock

def get_valeur_stock() -> float:
    """Calcule la valeur totale du stock"""
    total = 0.0
    for produit in _PRODUITS.values():
        if produit.statut == StatutProduit.ACTIF:
            total += produit.quantite_stock * produit.prix_achat
    return total

def produits_en_rupture() -> List[Produit]:
    """Liste les produits en rupture ou en alerte"""
    resultats = []
    for produit in _PRODUITS.values():
        if produit.quantite_stock <= produit.seuil_alerte:
            resultats.append(produit)
    return resultats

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

def _verifier_seuil_alerte(produit: Produit):
    """Vérifie si le produit atteint le seuil d'alerte"""
    if produit.quantite_stock <= 0:
        produit.statut = StatutProduit.EPUISE
    elif produit.quantite_stock <= produit.seuil_alerte:
        produit.statut = StatutProduit.RUPTURE
    else:
        produit.statut = StatutProduit.ACTIF

def _generer_id_mouvement() -> str:
    """Génère un ID unique pour un mouvement"""
    return f"MOV-{len(_MOUVEMENTS) + 1:04d}"

# ========== RAPPORTS ==========

def rapport_mouvements_journaliers(date: Optional[datetime] = None) -> dict:
    """Rapport des mouvements pour une journée"""
    if date is None:
        date = datetime.now()
    
    debut = datetime(date.year, date.month, date.day, 0, 0, 0)
    fin = datetime(date.year, date.month, date.day, 23, 59, 59)
    
    mouvements_jour = [m for m in _MOUVEMENTS if debut <= m.date_mouvement <= fin]
    
    entree_total = sum(m.quantite for m in mouvements_jour if m.type_mouvement == TypeMouvement.ENTREE)
    sortie_total = sum(m.quantite for m in mouvements_jour if m.type_mouvement == TypeMouvement.SORTIE)
    
    return {
        "date": date.date(),
        "nb_mouvements": len(mouvements_jour),
        "entree_total": entree_total,
        "sortie_total": sortie_total,
        "mouvements": mouvements_jour
    }
    
    
    