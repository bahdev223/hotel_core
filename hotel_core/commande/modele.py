# hotel_core/commande/modele.py
"""
Modèle central de commande pour tout l'ERP
Toutes les commandes (restaurant, bar, room service) utilisent cette structure
"""

from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum
from datetime import datetime


class SourceCommande(str, Enum):
    """Source de la commande"""
    RESTAURANT = "RESTAURANT"      # Commande au restaurant
    BAR = "BAR"                    # Commande au bar
    ROOM_SERVICE = "ROOM_SERVICE"  # Commande en chambre
    LIVRAISON = "LIVRAISON"        # Livraison à domicile
    EMPORTER = "EMPORTER"          # À emporter
    INTERNET = "INTERNET"          # Commande en ligne


class StatutCommandeGlobal(str, Enum):
    """Statut global d'une commande (indépendant de la source)"""
    EN_ATTENTE = "EN_ATTENTE"          # Créée, en attente de validation
    VALIDEE = "VALIDEE"                # Validée, envoyée en production
    EN_PREPARATION = "EN_PREPARATION"  # En cours de préparation
    PRETE = "PRETE"                    # Prête à être servie/livrée
    SERVIE = "SERVIE"                  # Servie au client
    FACTUREE = "FACTUREE"              # Facturée
    ANNULEE = "ANNULEE"                # Annulée


class ModePaiement(str, Enum):
    """Mode de paiement"""
    ESPECES = "ESPECES"
    CARTE = "CARTE"
    ORANGE_MONEY = "ORANGE_MONEY"
    WAVE = "WAVE"
    FREE_MONEY = "FREE_MONEY"
    VIREMENT = "VIREMENT"
    CHEQUE = "CHEQUE"


@dataclass
class LigneCommande:
    """Ligne d'une commande"""
    menu_item_id: str      # ID du menu item (ce que le client a commandé)
    quantite: int
    prix_unitaire: float   # Prix au moment de la commande (snapshot)
    notes: Optional[str] = None
    
    @property
    def montant(self) -> float:
        return self.quantite * self.prix_unitaire


@dataclass
class Commande:
    """
    Commande centrale - Cœur du système
    Toutes les commandes de l'ERP passent par ici
    """
    id: str
    source: SourceCommande
    lignes: List[LigneCommande]
    statut: StatutCommandeGlobal = StatutCommandeGlobal.EN_ATTENTE
    
    # Client
    client_id: Optional[str] = None
    client_nom: Optional[str] = None  # Snapshot pour les commandes sans compte
    
    # Chambre (pour room service)
    chambre_numero: Optional[str] = None
    
    # Table (pour restaurant)
    table_numero: Optional[str] = None
    
    # Paiement
    mode_paiement: Optional[ModePaiement] = None
    montant_total: float = 0.0
    montant_remise: float = 0.0
    montant_final: float = 0.0
    
    # Personnel
    serveur_id: Optional[str] = None
    caissier_id: Optional[str] = None
    
    # Dates
    date_commande: datetime = field(default_factory=datetime.now)
    date_validation: Optional[datetime] = None
    date_facturation: Optional[datetime] = None
    
    # Autres
    notes: Optional[str] = None
    facture_id: Optional[str] = None  # Lien vers la facture
    
    def __post_init__(self):
        """Calcule automatiquement les montants"""
        self.montant_total = sum(l.montant for l in self.lignes)
        self.montant_final = self.montant_total - self.montant_remise
    
    @property
    def est_payee(self) -> bool:
        return self.statut == StatutCommandeGlobal.FACTUREE
    
    @property
    def est_annulee(self) -> bool:
        return self.statut == StatutCommandeGlobal.ANNULEE
    
    @property
    def peut_etre_modifiee(self) -> bool:
        """Vérifie si la commande peut encore être modifiée"""
        return self.statut in [
            StatutCommandeGlobal.EN_ATTENTE,
            StatutCommandeGlobal.VALIDEE
        ]
        
        