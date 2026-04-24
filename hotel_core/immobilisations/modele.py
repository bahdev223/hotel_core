# hotel_core/immobilisations/modele.py
"""
Modèles pour la gestion des immobilisations
"""

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional, List
from enum import Enum


class TypeBien(str, Enum):
    """Type de bien immobilisé"""
    MATERIEL = "MATERIEL"
    MOBILIER = "MOBILIER"
    VEHICULE = "VEHICULE"
    IMMOBILIER = "IMMOBILIER"
    AGENCEMENT = "AGENCEMENT"
    INFORMATIQUE = "INFORMATIQUE"
    AUTRE = "AUTRE"


class MethodeAmortissement(str, Enum):
    """Méthode d'amortissement"""
    LINEAIRE = "LINEAIRE"
    DECLINANT = "DECLINANT"


class StatutBien(str, Enum):
    """Statut du bien"""
    ACTIF = "ACTIF"
    AMORTI = "AMORTI"
    CEDE = "CEDE"
    MIS_AU_REBUT = "MIS_AU_REBUT"


@dataclass
class Immobilisation:
    """Immobilisation (bien durable)"""
    id: str
    code: str
    libelle: str
    type_bien: TypeBien
    date_acquisition: date
    valeur_achat: Decimal
    duree_ans: int = 5
    methode: MethodeAmortissement = MethodeAmortissement.LINEAIRE
    valeur_residuelle: Decimal = Decimal(0)
    compte_immobilisation: str = "218"
    compte_amortissement: str = "281"
    compte_charge: str = "681"
    statut: StatutBien = StatutBien.ACTIF
    fournisseur: Optional[str] = None
    facture_ref: Optional[str] = None
    date_mise_service: Optional[date] = None
    notes: Optional[str] = None
    
    def __post_init__(self):
        if self.date_mise_service is None:
            self.date_mise_service = self.date_acquisition
    
    @property
    def base_amortissable(self) -> Decimal:
        return self.valeur_achat - self.valeur_residuelle
    
    @property
    def taux_annuel(self) -> float:
        if self.duree_ans <= 0:
            return 0
        return 100 / self.duree_ans
    
    @property
    def amortissement_annuel(self) -> Decimal:
        if self.duree_ans <= 0:
            return Decimal(0)
        return self.base_amortissable / self.duree_ans
    
    @property
    def amortissement_mensuel(self) -> Decimal:
        return self.amortissement_annuel / 12
    
    def amortissement_cumule(self, date_calcul: date) -> Decimal:
        if date_calcul <= self.date_mise_service:
            return Decimal(0)
        
        mois = (date_calcul.year - self.date_mise_service.year) * 12 + \
               (date_calcul.month - self.date_mise_service.month)
        
        if mois <= 0:
            return Decimal(0)
        
        mois_max = self.duree_ans * 12
        mois = min(mois, mois_max)
        
        return self.amortissement_mensuel * mois
    
    def valeur_nette_comptable(self, date_calcul: date) -> Decimal:
        vnc = self.valeur_achat - self.amortissement_cumule(date_calcul)
        return max(vnc, Decimal(0))
    
    @property
    def est_totalement_amorti(self) -> bool:
        return self.valeur_nette_comptable(date.today()) <= 0


@dataclass
class EcritureAmortissement:
    date: date
    immobilisation_id: str
    libelle: str
    montant: Decimal
    compte_debit: str
    compte_credit: str
    period: str


@dataclass
class CessionBien:
    id: str
    immobilisation_id: str
    date_cession: date
    prix_cession: Decimal
    frais: Decimal = Decimal(0)
    acheteur: Optional[str] = None
    notes: Optional[str] = None
    
    @property
    def plus_value(self) -> Decimal:
        return self.prix_cession - self.frais
    
    