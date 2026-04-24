from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import date

class TypeClient(str, Enum):
    PARTICULIER = "PARTICULIER"
    ENTREPRISE = "ENTREPRISE"
    AGENCE = "AGENCE"

class StatutClient(str, Enum):
    ACTIF = "ACTIF"
    INACTIF = "INACTIF"
    BLACKLIST = "BLACKLIST"

@dataclass
class Client:
    id: str
    nom: str
    telephone: str
    email: Optional[str] = None
    adresse: Optional[str] = None
    type_client: TypeClient = TypeClient.PARTICULIER
    statut: StatutClient = StatutClient.ACTIF
    date_inscription: date = None
    
    def __post_init__(self):
        if self.date_inscription is None:
            self.date_inscription = date.today()
            
            