# hotel_core/restaurant/modele/table.py
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime
from .enums import StatutTable


@dataclass
class Table:
    """Table du restaurant"""
    numero: str
    capacite: int
    statut: StatutTable = StatutTable.LIBRE
    zone: Optional[str] = None
    serveur_id: Optional[str] = None
    commande_id: Optional[str] = None
    heure_arrivee: Optional[datetime] = None
    nombre_couverts: int = 0


@dataclass
class FileAttente:
    """File d'attente des clients"""
    id: str
    nombre_personnes: int
    nom_client: Optional[str] = None
    telephone: Optional[str] = None
    date_entree: datetime = field(default_factory=datetime.now)
    table_assigned: Optional[str] = None
    statut: str = "EN_ATTENTE"
    
    
    