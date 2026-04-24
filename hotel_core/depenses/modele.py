# hotel_core/depenses/modele.py
"""
Module Dépenses - Gestion des charges de l'hôtel
"""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum
from datetime import date, datetime


class CategorieDepense(str, Enum):
    """Catégories de dépenses"""
    SALAIRES = "SALAIRES"
    ELECTRICITE = "ELECTRICITE"
    EAU = "EAU"
    GAZ = "GAZ"
    TELECOM = "TELECOM"
    ENTRETIEN = "ENTRETIEN"
    BLANCHISSERIE = "BLANCHISSERIE"
    FOURNITURES = "FOURNITURES"
    ALIMENTATION = "ALIMENTATION"
    BOISSONS = "BOISSONS"
    MARKETING = "MARKETING"
    IMPOTS = "IMPOTS"
    ASSURANCE = "ASSURANCE"
    LOYER = "LOYER"
    DIVER = "DIVER"


class ModePaiementDepense(str, Enum):
    ESPECES = "ESPECES"
    CARTE = "CARTE"
    VIREMENT = "VIREMENT"
    CHEQUE = "CHEQUE"
    MOBILE_MONEY = "MOBILE_MONEY"


class StatutDepense(str, Enum):
    BROUILLON = "BROUILLON"
    VALIDEE = "VALIDEE"
    PAYEE = "PAYEE"
    ANNULEE = "ANNULEE"


@dataclass
class Depense:
    """Dépense de l'hôtel"""
    id: str
    reference: str
    date_depense: date
    categorie: CategorieDepense
    montant: float
    description: str
    fournisseur: Optional[str] = None
    facture_ref: Optional[str] = None
    mode_paiement: ModePaiementDepense = ModePaiementDepense.ESPECES
    statut: StatutDepense = StatutDepense.BROUILLON
    beneficiaire: Optional[str] = None
    notes: Optional[str] = None
    created_by: Optional[str] = None
    date_creation: datetime = field(default_factory=datetime.now)
    date_paiement: Optional[datetime] = None
    
    @property
    def est_payee(self) -> bool:
        return self.statut == StatutDepense.PAYEE
    
    @property
    def est_validee(self) -> bool:
        return self.statut == StatutDepense.VALIDEE


@dataclass
class Budget:
    """Budget par catégorie"""
    id: str
    categorie: CategorieDepense
    annee: int
    mois: int
    montant_prevu: float
    montant_reel: float = 0.0
    notes: Optional[str] = None
    
    @property
    def ecart(self) -> float:
        return self.montant_reel - self.montant_prevu
    
    @property
    def pourcentage_consommation(self) -> float:
        if self.montant_prevu == 0:
            return 0
        return (self.montant_reel / self.montant_prevu) * 100
    
    
    