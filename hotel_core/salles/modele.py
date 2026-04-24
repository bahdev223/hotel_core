from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum
from datetime import datetime, date

class TypeSalle(str, Enum):
    REUNION = "REUNION"
    CONFERENCE = "CONFERENCE"
    SEMINAIRE = "SEMINAIRE"
    BANQUET = "BANQUET"
    FETE = "FETE"

class StatutSalle(str, Enum):
    LIBRE = "LIBRE"
    RESERVEE = "RESERVEE"
    OCCUPEE = "OCCUPEE"
    MAINTENANCE = "MAINTENANCE"

class StatutReservationSalle(str, Enum):
    CONFIRMEE = "CONFIRMEE"
    ANNULEE = "ANNULEE"
    TERMINEE = "TERMINEE"
    EN_ATTENTE = "EN_ATTENTE"

@dataclass
class Salle:
    id: str
    nom: str
    type_salle: TypeSalle
    capacite: int
    prix_heure: float
    equipements: List[str] = field(default_factory=list)  # ["video-projecteur", "tableau", "wifi", etc.]
    statut: StatutSalle = StatutSalle.LIBRE
    description: Optional[str] = None
    surface_m2: Optional[float] = None

@dataclass
class ReservationSalle:
    id: str
    salle_id: str
    client_id: str  # Entreprise ou particulier
    date_debut: datetime
    date_fin: datetime
    statut: StatutReservationSalle = StatutReservationSalle.CONFIRMEE
    montant_total: float = 0.0
    nombre_personnes: Optional[int] = None
    besoins_specifiques: Optional[str] = None  # Catering, matériel, etc.
    date_reservation: datetime = field(default_factory=datetime.now)
    
    