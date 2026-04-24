# hotel_core/production/modele.py
"""
Modèles pour le module Production
Gère la production en cuisine et la consommation des stocks
"""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum
from datetime import datetime


class PosteCuisine(str, Enum):
    """Postes de production en cuisine"""
    CUISINE = "CUISINE"
    GRILL = "GRILL"
    FRITEUSE = "FRITEUSE"
    PATISSERIE = "PATISSERIE"
    BAR = "BAR"
    ENTREE = "ENTREE"
    SALADE = "SALADE"


class StatutPreparation(str, Enum):
    """Statut d'une préparation"""
    EN_ATTENTE = "EN_ATTENTE"
    EN_COURS = "EN_COURS"
    TERMINE = "TERMINE"
    ANNULE = "ANNULE"


@dataclass
class Preparation:
    """Une préparation en cuisine"""
    id: str
    commande_id: str
    menu_item_id: str
    menu_item_nom: str
    recette_id: str
    quantite: int
    poste: PosteCuisine
    statut: StatutPreparation = StatutPreparation.EN_ATTENTE
    notes: Optional[str] = None
    date_creation: datetime = field(default_factory=datetime.now)
    date_debut: Optional[datetime] = None
    date_fin: Optional[datetime] = None
    
    @property
    def temps_preparation_minutes(self) -> Optional[int]:
        if self.date_debut and self.date_fin:
            return int((self.date_fin - self.date_debut).total_seconds() / 60)
        return None


@dataclass
class ProductionLog:
    """Log de production pour audit"""
    id: str
    preparation_id: str
    action: str
    utilisateur: str
    details: Optional[str] = None
    date_action: datetime = field(default_factory=datetime.now)
    
    