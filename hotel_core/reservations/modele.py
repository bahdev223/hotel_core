# hotel_core/reservations/modele.py
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal

# ========== ENUMS COMMUNS ==========

class TypeReservation(str, Enum):
    """Type de réservation"""
    CHAMBRE = "CHAMBRE"
    EVENEMENT = "EVENEMENT"

# ========== ENUMS POUR CHAMBRES ==========

class StatutReservationChambre(str, Enum):
    """Statut d'une réservation de chambre"""
    CONFIRMEE = "CONFIRMEE"
    ANNULEE = "ANNULEE"
    TERMINEE = "TERMINEE"
    NO_SHOW = "NO_SHOW"  # Client pas venu

# ========== ENUMS POUR ÉVÉNEMENTS ==========

class TypeEvenement(str, Enum):
    """Type d'événement"""
    SEMINAIRE = "SEMINAIRE"
    MARIAGE = "MARIAGE"
    ANNIVERSAIRE = "ANNIVERSAIRE"
    CONFERENCE = "CONFERENCE"
    FORMATION = "FORMATION"
    PRIVE = "PRIVE"
    PROFESSIONNEL = "PROFESSIONNEL"
    GALA = "GALA"
    REUNION = "REUNION"
    AUTRE = "AUTRE"

class StatutReservationEvenement(str, Enum):
    """Statut d'une réservation d'événement"""
    EN_ATTENTE = "EN_ATTENTE"
    CONFIRMEE = "CONFIRMEE"
    ANNULEE = "ANNULEE"
    TERMINEE = "TERMINEE"
    REPORTEE = "REPORTEE"

class StatutSalle(str, Enum):
    """Statut d'une salle"""
    LIBRE = "LIBRE"
    RESERVEE = "RESERVEE"
    OCCUPEE = "OCCUPEE"
    NETTOYAGE = "NETTOYAGE"

# ========== MODÈLE POUR CHAMBRES ==========

@dataclass
class ReservationChambre:
    """Réservation d'une chambre"""
    id: str
    chambre_numero: str
    client_id: str
    date_debut: date
    date_fin: date
    statut: StatutReservationChambre = StatutReservationChambre.CONFIRMEE
    montant_total: Optional[float] = None
    notes: Optional[str] = None
    type_reservation: TypeReservation = TypeReservation.CHAMBRE
    date_creation: datetime = field(default_factory=datetime.now)
    
    def __post_init__(self):
        if self.date_debut >= self.date_fin:
            raise ValueError("La date de début doit être avant la date de fin")
    
    @property
    def nombre_nuits(self) -> int:
        """Calcule le nombre de nuits"""
        return (self.date_fin - self.date_debut).days
    
    @property
    def est_active(self) -> bool:
        """Vérifie si la réservation est active"""
        return self.statut == StatutReservationChambre.CONFIRMEE

# ========== MODÈLES POUR ÉVÉNEMENTS ==========

@dataclass
class SalleEvenement:
    """Salle pour événements"""
    id: str
    nom: str
    capacite: int
    type_salle: str  # réunion, banquet, conférence, etc.
    equipements: List[str] = field(default_factory=list)
    prix_location: Decimal = Decimal(0)
    description: Optional[str] = None
    actif: bool = True
    statut: StatutSalle = StatutSalle.LIBRE

@dataclass
class OptionEvenement:
    """Option supplémentaire (catering, décoration, animation, etc.)"""
    id: str
    nom: str
    categorie: str  # repas, boisson, decoration, animation, technique
    prix_unitaire: Decimal
    unite: str  # personne, heure, forfait, etc.
    description: Optional[str] = None
    actif: bool = True

@dataclass
class LigneOptionEvenement:
    """Ligne d'option commandée pour un événement"""
    option_id: str
    quantite: int
    prix_unitaire: Decimal
    notes: Optional[str] = None
    
    @property
    def total(self) -> Decimal:
        return self.prix_unitaire * self.quantite

@dataclass
class ReservationEvenement:
    """Réservation d'événement"""
    id: str
    client_id: str
    salles: List[str]  # IDs des salles réservées
    type_evenement: TypeEvenement
    date_debut: datetime
    date_fin: datetime
    nombre_personnes: int
    statut: StatutReservationEvenement = StatutReservationEvenement.CONFIRMEE
    options: List[LigneOptionEvenement] = field(default_factory=list)
    montant_total: Optional[Decimal] = None
    acompte: Decimal = Decimal(0)
    notes: Optional[str] = None
    contact_nom: Optional[str] = None
    contact_telephone: Optional[str] = None
    contact_email: Optional[str] = None
    date_creation: datetime = field(default_factory=datetime.now)
    type_reservation: TypeReservation = TypeReservation.EVENEMENT
    
    def __post_init__(self):
        if self.date_debut >= self.date_fin:
            raise ValueError("La date de début doit être avant la date de fin")
    
    def calculer_montant(self, prix_salles: Decimal) -> Decimal:
        """Calcule le montant total (salles + options)"""
        total_salles = prix_salles
        total_options = sum(opt.total for opt in self.options)
        self.montant_total = total_salles + total_options
        return self.montant_total
    
    @property
    def reste_a_payer(self) -> Decimal:
        """Montant restant à payer"""
        return (self.montant_total or 0) - self.acompte
    
    @property
    def duree_heures(self) -> float:
        """Durée de l'événement en heures"""
        delta = self.date_fin - self.date_debut
        return delta.total_seconds() / 3600

# ========== UNION TYPE ==========

Reservation = ReservationChambre | ReservationEvenement



