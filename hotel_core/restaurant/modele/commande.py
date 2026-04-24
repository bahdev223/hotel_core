# hotel_core/restaurant/modele/commande.py
from dataclasses import dataclass, field
from typing import Optional, List
from datetime import datetime
from .enums import StatutCommande, TypeCommande


@dataclass
class LigneCommande:
    """Ligne d'une commande"""
    produit_id: str
    quantite: int
    prix_unitaire: float
    notes: Optional[str] = None
    
    @property
    def total(self) -> float:
        return self.quantite * self.prix_unitaire


@dataclass
class CommandeRestaurant:
    """Commande du restaurant"""
    id: str
    table_numero: Optional[str]
    type_commande: TypeCommande
    lignes: List[LigneCommande] = field(default_factory=list)
    statut: StatutCommande = StatutCommande.EN_ATTENTE
    date_commande: datetime = field(default_factory=datetime.now)
    client_id: Optional[str] = None
    client_nom: Optional[str] = None
    serveur_id: Optional[str] = None
    montant_total: float = 0.0
    notes: Optional[str] = None
    
    def calculer_total(self) -> float:
        """Calcule le montant total de la commande"""
        self.montant_total = sum(l.total for l in self.lignes)
        return self.montant_total
    
    
    