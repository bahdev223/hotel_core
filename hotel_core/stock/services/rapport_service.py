# hotel_core/stock/services/rapport_service.py
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from ..modele import StatutProduit, TypeMouvement
from .mouvement_service import _MOUVEMENTS
from .produit_service import lister_produits


def rapport_mouvements_journaliers(date: Optional[datetime] = None) -> dict:
    """Rapport des mouvements pour une journée"""
    if date is None:
        date = datetime.now()
    
    debut = datetime(date.year, date.month, date.day, 0, 0, 0)
    fin = datetime(date.year, date.month, date.day, 23, 59, 59)
    
    mouvements_jour = [m for m in _MOUVEMENTS if debut <= m.date_mouvement <= fin]
    
    entree_total = sum(m.quantite for m in mouvements_jour if m.type_mouvement == TypeMouvement.ENTREE)
    sortie_total = sum(m.quantite for m in mouvements_jour if m.type_mouvement == TypeMouvement.SORTIE)
    valeur_entree = sum(m.montant for m in mouvements_jour if m.type_mouvement == TypeMouvement.ENTREE)
    valeur_sortie = sum(m.montant for m in mouvements_jour if m.type_mouvement == TypeMouvement.SORTIE)
    
    return {
        "date": date.date(),
        "nb_mouvements": len(mouvements_jour),
        "entree_total": entree_total,
        "sortie_total": sortie_total,
        "valeur_entree": valeur_entree,
        "valeur_sortie": valeur_sortie,
        "mouvements": mouvements_jour
    }


def rapport_rotation_stock(jours: int = 30) -> Dict[str, float]:
    """Calcule la rotation des produits sur une période"""
    debut = datetime.now() - timedelta(days=jours)
    
    rapport = {}
    for produit in lister_produits():
        mouvements = [m for m in _MOUVEMENTS 
                     if m.produit_id == produit.id 
                     and m.date_mouvement >= debut
                     and m.type_mouvement == TypeMouvement.SORTIE]
        
        quantite_vendue = sum(m.quantite for m in mouvements)
        
        if produit.quantite_stock > 0:
            rotation = quantite_vendue / produit.quantite_stock
        else:
            rotation = 0
        
        rapport[produit.nom] = round(rotation, 2)
    
    return rapport


def rapport_valeur_stock() -> dict:
    """Rapport détaillé de la valeur du stock"""
    from .mouvement_service import get_valeur_stock
    
    produits = lister_produits()
    par_categorie = {}
    
    for produit in produits:
        if produit.statut == StatutProduit.ACTIF:
            valeur = produit.quantite_stock * produit.prix_achat
            if produit.categorie not in par_categorie:
                par_categorie[produit.categorie] = 0
            par_categorie[produit.categorie] += valeur
    
    return {
        "valeur_totale": get_valeur_stock(),
        "par_categorie": par_categorie,
        "nb_produits_actifs": len([p for p in produits if p.statut == StatutProduit.ACTIF]),
        "nb_produits_rupture": len([p for p in produits if p.statut == StatutProduit.RUPTURE])
    }
    
    