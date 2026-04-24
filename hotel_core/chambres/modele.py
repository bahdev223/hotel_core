from dataclasses import dataclass
from enum import Enum

class StatutChambre(str, Enum):
    LIBRE = "LIBRE"
    OCCUPEE = "OCCUPEE"
    NETTOYAGE = "NETTOYAGE"
    RESERVEE = "RESERVEE"

@dataclass
class Chambre:
    numero: str
    type_chambre: str  # VIP, STANDARD, SUITE
    prix: float
    statut: StatutChambre = StatutChambre.LIBRE
    