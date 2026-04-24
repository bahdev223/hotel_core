# hotel_core/room_service/modele.py
"""
Module Room Service - Commandes depuis les chambres
"""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum
from datetime import datetime


class StatutCommandeRoom(str, Enum):
    """Statut d'une commande room service"""
    EN_ATTENTE = "EN_ATTENTE"      # Créée, en attente de validation
    VALIDEE = "VALIDEE"            # Validée par l'hôtel
    EN_PREPARATION = "EN_PREPARATION"
    PRETE = "PRETE"                # Prête à être livrée
    LIVREE = "LIVREE"              # Livrée à la chambre
    FACTUREE = "FACTUREE"
    ANNULEE = "ANNULEE"


class TypeService(str, Enum):
    """Type de service"""
    PETIT_DEJEUNER = "PETIT_DEJEUNER"
    REPAS = "REPAS"
    BOISSON = "BOISSON"
    SNACK = "SNACK"
    AUTRE = "AUTRE"


@dataclass
class LigneCommandeRoom:
    """Ligne de commande room service"""
    menu_item_id: str
    quantite: int
    prix_unitaire: float
    notes: Optional[str] = None


@dataclass
class CommandeRoom:
    """Commande room service"""
    id: str
    chambre_numero: str
    client_id: Optional[str] = None
    client_nom: Optional[str] = None
    lignes: List[LigneCommandeRoom] = field(default_factory=list)
    statut: StatutCommandeRoom = StatutCommandeRoom.EN_ATTENTE
    type_service: TypeService = TypeService.REPAS
    heure_livraison_souhaitee: Optional[datetime] = None
    instructions: Optional[str] = None
    montant_total: float = 0.0
    date_commande: datetime = field(default_factory=datetime.now)
    date_livraison: Optional[datetime] = None
    facture_id: Optional[str] = None
    
    def __post_init__(self):
        self.montant_total = sum(l.quantite * l.prix_unitaire for l in self.lignes)
        
        