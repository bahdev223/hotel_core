# hotel_core/facturation/modele.py
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal

class TypeFacture(str, Enum):
    """Type de facture"""
    CHAMBRE = "CHAMBRE"
    RESTAURANT = "RESTAURANT"
    BAR = "BAR"
    SALLE = "SALLE"
    SERVICE = "SERVICE"
    AVOIR = "AVOIR"

class StatutFacture(str, Enum):
    """Statut de la facture"""
    BROUILLON = "BROUILLON"
    EMISE = "EMISE"
    PAYEE = "PAYEE"
    IMPAYEE = "IMPAYEE"
    ANNULEE = "ANNULEE"
    EN_RELANCE = "EN_RELANCE"

class ModePaiement(str, Enum):
    """Mode de paiement"""
    ESPECES = "ESPECES"
    CARTE = "CARTE"
    VIREMENT = "VIREMENT"
    CHEQUE = "CHEQUE"
    MOBILE_MONEY = "MOBILE_MONEY"

class TypeTVA(str, Enum):
    """Taux de TVA"""
    TAUX_NORMAL = "20.0"
    TAUX_INTERMEDIAIRE = "10.0"
    TAUX_REDUIT = "5.5"
    TAUX_SUPER_REDUIT = "2.1"
    EXONERE = "0.0"

@dataclass
class LigneFacture:
    """Ligne de facture"""
    id: str
    description: str
    quantite: Decimal
    prix_unitaire: Decimal
    tva: TypeTVA
    remise: Decimal = Decimal(0)
    
    @property
    def montant_ht(self) -> Decimal:
        return self.quantite * self.prix_unitaire
    
    @property
    def montant_remise(self) -> Decimal:
        return self.montant_ht * (self.remise / 100)
    
    @property
    def montant_ht_apres_remise(self) -> Decimal:
        return self.montant_ht - self.montant_remise
    
    @property
    def montant_tva(self) -> Decimal:
        taux = Decimal(self.tva.value) / 100
        return self.montant_ht_apres_remise * taux
    
    @property
    def montant_ttc(self) -> Decimal:
        return self.montant_ht_apres_remise + self.montant_tva

@dataclass
class Paiement:
    """Paiement d'une facture"""
    id: str
    facture_id: str
    montant: Decimal
    mode: ModePaiement
    date_paiement: datetime = field(default_factory=datetime.now)
    reference: Optional[str] = None
    notes: Optional[str] = None

@dataclass
class Facture:
    """Facture principale"""
    id: str
    numero: str
    client_id: str
    type_facture: TypeFacture
    date_emission: date
    date_echeance: date
    lignes: List[LigneFacture] = field(default_factory=list)
    paiements: List[Paiement] = field(default_factory=list)
    statut: StatutFacture = StatutFacture.EMISE
    notes: Optional[str] = None
    reference_reservation: Optional[str] = None
    
    @property
    def total_ht(self) -> Decimal:
        return sum(l.montant_ht_apres_remise for l in self.lignes)
    
    @property
    def total_tva(self) -> Decimal:
        return sum(l.montant_tva for l in self.lignes)
    
    @property
    def total_ttc(self) -> Decimal:
        return sum(l.montant_ttc for l in self.lignes)
    
    @property
    def total_paye(self) -> Decimal:
        return sum(p.montant for p in self.paiements if p)
    
    @property
    def reste_a_payer(self) -> Decimal:
        return self.total_ttc - self.total_paye
    
    @property
    def est_impayee(self) -> bool:
        return self.reste_a_payer > 0 and self.date_echeance < date.today()
    
    def ajouter_paiement(self, paiement: Paiement) -> None:
        self.paiements.append(paiement)
        if self.reste_a_payer <= 0:
            self.statut = StatutFacture.PAYEE
            