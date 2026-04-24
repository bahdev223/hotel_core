# hotel_core/stock/modele.py
from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum
from datetime import datetime


class Unite(str, Enum):
    KG = "kg"
    G = "g"
    L = "l"
    ML = "ml"
    PIECE = "piece"
    BOUTEILLE = "bouteille"
    CARTON = "carton"
    SACHET = "sachet"


class TypeMouvement(str, Enum):
    ENTREE = "ENTREE"      # Achat, réception
    SORTIE = "SORTIE"      # Consommation, vente
    RETOUR = "RETOUR"      # Retour fournisseur
    INVENTAIRE = "INVENTAIRE"  # Ajustement inventaire


class StatutProduit(str, Enum):
    ACTIF = "ACTIF"
    INACTIF = "INACTIF"
    RUPTURE = "RUPTURE"
    EPUISE = "EPUISE"


class RaisonMouvement(str, Enum):
    """🔥 NOUVEAU : Raison typée pour les mouvements"""
    ACHAT = "ACHAT"
    VENTE = "VENTE"
    RESTAURANT = "RESTAURANT"
    BAR = "BAR"
    CHAMBRE = "CHAMBRE"
    PERTE = "PERTE"
    CASSE = "CASSE"
    INVENTAIRE = "INVENTAIRE"
    TRANSFERT = "TRANSFERT"


@dataclass
class Produit:
    """Produit en stock"""
    id: str
    nom: str
    categorie: str
    unite: Unite
    quantite_stock: float = 0.0
    seuil_alerte: float = 0.0
    prix_achat: float = 0.0
    prix_vente: float = 0.0
    statut: StatutProduit = StatutProduit.ACTIF
    emplacement: Optional[str] = None
    fournisseur: Optional[str] = None
    code_barre: Optional[str] = None
    
    @property
    def valeur_stock(self) -> float:
        """Valeur totale du stock"""
        return self.quantite_stock * self.prix_achat
    
    @property
    def est_en_rupture(self) -> bool:
        return self.quantite_stock <= self.seuil_alerte


@dataclass
class MouvementStock:
    """Mouvement de stock avec prix unitaire et montant"""
    id: str
    produit_id: str
    type_mouvement: TypeMouvement
    quantite: float
    raison: RaisonMouvement  # 🔥 TYPÉ maintenant
    prix_unitaire: float = 0.0  # 🔥 NOUVEAU
    montant: float = 0.0  # 🔥 NOUVEAU
    date_mouvement: datetime = field(default_factory=datetime.now)
    reference: Optional[str] = None
    utilisateur: Optional[str] = None
    notes: Optional[str] = None
    
    def __post_init__(self):
        """Calcule automatiquement le montant"""
        if self.montant == 0 and self.prix_unitaire > 0:
            self.montant = self.quantite * self.prix_unitaire


@dataclass
class LigneInventaire:
    """🔥 NOUVEAU : Ligne d'inventaire typée"""
    produit_id: str
    quantite_theorique: float
    quantite_reelle: float
    
    @property
    def ecart(self) -> float:
        return self.quantite_reelle - self.quantite_theorique
    
    @property
    def a_ajuster(self) -> bool:
        return self.ecart != 0


@dataclass
class Inventaire:
    """Inventaire avec lignes typées"""
    id: str
    date_inventaire: datetime = field(default_factory=datetime.now)
    lignes: List[LigneInventaire] = field(default_factory=list)  # 🔥 TYPÉ
    statut: str = "BROUILLON"  # BROUILLON, VALIDE, ANNULE
    responsable: Optional[str] = None
    notes: Optional[str] = None
    
    @property
    def total_ecart(self) -> float:
        return sum(l.ecart for l in self.lignes)
    
    @property
    def nb_lignes_a_ajuster(self) -> int:
        return len([l for l in self.lignes if l.a_ajuster])
    
    
    