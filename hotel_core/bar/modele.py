# hotel_core/bar/modele.py
from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum
from datetime import datetime, date
from decimal import Decimal


class StatutTableBar(str, Enum):
    LIBRE = "LIBRE"
    OCCUPEE = "OCCUPEE"
    RESERVEE = "RESERVEE"


class TypeCommandeBar(str, Enum):
    SUR_PLACE = "SUR_PLACE"
    EMPORTER = "EMPORTER"
    LIVRAISON = "LIVRAISON"
    ROOM_SERVICE = "ROOM_SERVICE"


class StatutCommandeBar(str, Enum):
    EN_ATTENTE = "EN_ATTENTE"
    EN_PREPARATION = "EN_PREPARATION"
    SERVI = "SERVI"
    FACTURE = "FACTURE"
    ANNULE = "ANNULE"


class TypeProduitBar(str, Enum):
    BOISSON = "BOISSON"
    BIERE = "BIERE"
    COCKTAIL = "COCKTAIL"
    JUS = "JUS"
    EAU = "EAU"
    SNACK = "SNACK"
    ALCOOL = "ALCOOL"


class UniteProduitBar(str, Enum):
    UNITE = "UNITE"
    LITRE = "LITRE"
    CL = "CL"
    ML = "ML"
    KG = "KG"
    G = "G"


class TypeMouvementBar(str, Enum):
    ENTREE = "ENTREE"
    SORTIE = "SORTIE"
    INVENTAIRE = "INVENTAIRE"


class RaisonMouvementBar(str, Enum):
    ACHAT = "ACHAT"
    VENTE = "VENTE"
    CONSOMMATION = "CONSOMMATION"
    CASSE = "CASSE"
    INVENTAIRE = "INVENTAIRE"
    TRANSFERT = "TRANSFERT"
    PEREMPTION = "PEREMPTION"


@dataclass
class ProduitBar:
    """Produit simple pour le bar"""
    id: str
    code: str
    nom: str
    type_produit: TypeProduitBar
    unite_base: UniteProduitBar
    prix: Decimal
    quantite_stock: Decimal = Decimal(0)
    seuil_alerte: Decimal = Decimal(0)
    description: Optional[str] = None
    image_url: Optional[str] = None
    actif: bool = True
    ordre: int = 0
    
    @property
    def est_en_rupture(self) -> bool:
        return self.quantite_stock <= 0
    
    @property
    def est_en_alerte(self) -> bool:
        return 0 < self.quantite_stock <= self.seuil_alerte
    
    @property
    def valeur_stock(self) -> Decimal:
        return self.quantite_stock * self.prix


@dataclass
class SousUniteBar:
    """Sous-unité pour un produit (ex: 1 caisse = 24 bouteilles)"""
    id: str
    produit_id: str
    nom: str
    facteur: Decimal
    prix: Optional[Decimal] = None
    actif: bool = True
    
    @property
    def prix_reel(self) -> Decimal:
        if self.prix and self.prix > 0:
            return self.prix
        # Récupérer le produit et multiplier
        return Decimal(0)  # Sera calculé avec le produit


@dataclass
class LotBar:
    """Lot de produit avec traçabilité"""
    id: str
    produit_id: str
    numero: str
    quantite: Decimal
    date_peremption: Optional[date] = None
    date_entree: date = field(default_factory=date.today)
    fournisseur: Optional[str] = None
    prix_achat: Optional[Decimal] = None
    actif: bool = True
    
    @property
    def est_perime(self) -> bool:
        if not self.date_peremption:
            return False
        return self.date_peremption < date.today()
    
    @property
    def expire_bientot(self, jours: int = 30) -> bool:
        if not self.date_peremption:
            return False
        from datetime import timedelta
        return self.date_peremption <= date.today() + timedelta(days=jours)
    
    @property
    def jours_restants(self) -> int:
        if not self.date_peremption:
            return -1
        delta = self.date_peremption - date.today()
        return max(0, delta.days)


@dataclass
class MouvementStockBar:
    """Mouvement de stock pour le bar"""
    id: str
    produit_id: str
    lot_id: Optional[str] = None
    type_mouvement: TypeMouvementBar = TypeMouvementBar.ENTREE
    quantite: Decimal = Decimal(0)
    raison: RaisonMouvementBar = RaisonMouvementBar.ACHAT
    reference: Optional[str] = None
    utilisateur: Optional[str] = None
    date_mouvement: datetime = field(default_factory=datetime.now)
    notes: Optional[str] = None


@dataclass
class LigneCommandeBar:
    recette_id: str
    quantite: int
    prix_unitaire: float
    notes: Optional[str] = None


@dataclass
class CommandeBar:
    id: str
    table_numero: Optional[str]
    type_commande: TypeCommandeBar
    lignes: List[LigneCommandeBar]
    statut: StatutCommandeBar = StatutCommandeBar.EN_ATTENTE
    date_commande: datetime = field(default_factory=datetime.now)
    client_id: Optional[str] = None
    montant_total: float = 0.0
    notes: Optional[str] = None


@dataclass
class TableBar:
    """Table du bar"""
    numero: str
    capacite: int
    statut: StatutTableBar = StatutTableBar.LIBRE
    zone: Optional[str] = None
    serveur_id: Optional[str] = None
    commande_id: Optional[str] = None
    heure_arrivee: Optional[datetime] = None


@dataclass
class FileAttenteBar:
    """File d'attente des clients au bar"""
    id: str
    nombre_personnes: int
    nom_client: Optional[str] = None
    telephone: Optional[str] = None
    date_entree: datetime = field(default_factory=datetime.now)
    table_assigned: Optional[str] = None
    statut: str = "EN_ATTENTE"
    
    