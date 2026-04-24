# hotel_core/facturation/service.py
from typing import List, Optional
from datetime import date, datetime
import uuid
from .modele import Facture, LigneFacture, Paiement, StatutFacture, TypeFacture

_FACTURES: List[Facture] = []

def generer_numero_facture() -> str:
    """Génère un numéro de facture unique"""
    annee = date.today().year
    mois = date.today().month
    count = len([f for f in _FACTURES if f.date_emission.year == annee and f.date_emission.month == mois]) + 1
    return f"F-{annee}{mois:02d}-{count:04d}"

def creer_facture(facture: Facture) -> Facture:
    """Crée une nouvelle facture"""
    if not facture.numero:
        facture.numero = generer_numero_facture()
    _FACTURES.append(facture)
    return facture

def get_facture(facture_id: str) -> Optional[Facture]:
    """Récupère une facture par ID"""
    for facture in _FACTURES:
        if facture.id == facture_id:
            return facture
    return None

def get_facture_by_numero(numero: str) -> Optional[Facture]:
    """Récupère une facture par numéro"""
    for facture in _FACTURES:
        if facture.numero == numero:
            return facture
    return None

def lister_factures(
    client_id: Optional[str] = None,
    statut: Optional[StatutFacture] = None,
    type_facture: Optional[TypeFacture] = None,
    date_debut: Optional[date] = None,
    date_fin: Optional[date] = None
) -> List[Facture]:
    """Liste les factures avec filtres"""
    resultats = _FACTURES.copy()
    
    if client_id:
        resultats = [f for f in resultats if f.client_id == client_id]
    if statut:
        resultats = [f for f in resultats if f.statut == statut]
    if type_facture:
        resultats = [f for f in resultats if f.type_facture == type_facture]
    if date_debut:
        resultats = [f for f in resultats if f.date_emission >= date_debut]
    if date_fin:
        resultats = [f for f in resultats if f.date_emission <= date_fin]
    
    return sorted(resultats, key=lambda x: x.date_emission, reverse=True)

def enregistrer_paiement(facture_id: str, paiement: Paiement) -> Optional[Facture]:
    """Enregistre un paiement sur une facture"""
    facture = get_facture(facture_id)
    if not facture:
        return None
    
    facture.ajouter_paiement(paiement)
    return facture

def annuler_facture(facture_id: str) -> Optional[Facture]:
    """Annule une facture"""
    facture = get_facture(facture_id)
    if not facture:
        return None
    
    if facture.statut == StatutFacture.PAYEE:
        raise ValueError("Impossible d'annuler une facture déjà payée")
    
    facture.statut = StatutFacture.ANNULEE
    return facture

def statistiques_facturation() -> dict:
    """Statistiques de facturation"""
    factures = _FACTURES
    
    total_emises = len([f for f in factures if f.statut == StatutFacture.EMISE])
    total_payees = len([f for f in factures if f.statut == StatutFacture.PAYEE])
    total_impayees = len([f for f in factures if f.statut == StatutFacture.IMPAYEE])
    total_annulees = len([f for f in factures if f.statut == StatutFacture.ANNULEE])
    
    ca_total = sum(f.total_ttc for f in factures if f.statut != StatutFacture.ANNULEE)
    ca_encaisse = sum(f.total_paye for f in factures if f.statut != StatutFacture.ANNULEE)
    ca_impaye = sum(f.reste_a_payer for f in factures if f.statut == StatutFacture.IMPAYEE)
    
    return {
        'total': len(factures),
        'emises': total_emises,
        'payees': total_payees,
        'impayees': total_impayees,
        'annulees': total_annulees,
        'ca_total': ca_total,
        'ca_encaisse': ca_encaisse,
        'ca_impaye': ca_impaye,
    }
    

def chiffre_affaires():
    pass