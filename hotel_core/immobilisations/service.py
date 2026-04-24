# hotel_core/immobilisations/service.py
from typing import List, Dict, Optional
from datetime import date
from decimal import Decimal
from .modele import Immobilisation, EcritureAmortissement, StatutBien

_IMMOBILISATIONS: Dict[str, Immobilisation] = {}

def ajouter_immobilisation(bien: Immobilisation) -> Immobilisation:
    """Ajoute une immobilisation"""
    _IMMOBILISATIONS[bien.id] = bien
    return bien

def get_immobilisation(bien_id: str) -> Optional[Immobilisation]:
    return _IMMOBILISATIONS.get(bien_id)

def lister_immobilisations(actif: bool = True) -> List[Immobilisation]:
    return [b for b in _IMMOBILISATIONS.values() if b.actif == actif]

def generer_ecritures_amortissement(date_ecriture: date) -> List[EcritureAmortissement]:
    """Génère les écritures d'amortissement pour tous les biens"""
    ecritures = []
    for bien in _IMMOBILISATIONS.values():
        if not bien.actif:
            continue
        
        montant = bien.amortissement_mensuel
        if montant <= 0:
            continue
        
        ecriture = EcritureAmortissement(
            date=date_ecriture,
            immobilisation_id=bien.id,
            montant=montant,
            compte_debit=bien.compte_charge,
            compte_credit=bien.compte_amortissement,
            libelle=f"Dotation amortissement {bien.libelle}"
        )
        ecritures.append(ecriture)
    
    return ecritures

# hotel_core/immobilisations/service.py (ajouter à la fin)

def valeur_totale_immobilisations(date_calcul: date) -> Decimal:
    """Calcule la valeur totale nette des immobilisations"""
    total = Decimal(0)
    for bien in _IMMOBILISATIONS.values():
        if bien.statut == StatutBien.ACTIF:
            total += bien.valeur_nette_comptable(date_calcul)
    return total



