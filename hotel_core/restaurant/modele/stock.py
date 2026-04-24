# hotel_core/restaurant/modele/stock.py
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime
from .enums import (
    CategorieProduit, UniteProduit,
    TypeMouvementStock, RaisonMouvementStock
)


@dataclass
class ProduitRestaurant:
    """Produit du restaurant (stock intégré)"""
    id: str
    nom: str
    categorie: CategorieProduit
    prix_vente: float
    prix_achat: float = 0.0
    quantite_stock: float = 0.0
    seuil_alerte: float = 0.0
    unite: UniteProduit = UniteProduit.PIECE
    description: Optional[str] = None
    actif: bool = True
    code_barre: Optional[str] = None
    
    @property
    def valeur_stock(self) -> float:
        return self.quantite_stock * self.prix_achat
    
    @property
    def marge_unitaire(self) -> float:
        return self.prix_vente - self.prix_achat
    
    @property
    def est_en_rupture(self) -> bool:
        return self.quantite_stock <= 0
    
    @property
    def est_en_alerte(self) -> bool:
        return 0 < self.quantite_stock <= self.seuil_alerte


@dataclass
class MouvementStockRestaurant:
    """Mouvement de stock du restaurant"""
    id: str
    produit_id: str
    quantite: float
    type_mouvement: TypeMouvementStock
    raison: RaisonMouvementStock
    reference: Optional[str] = None
    date_mouvement: datetime = field(default_factory=datetime.now)
    utilisateur: Optional[str] = None
    notes: Optional[str] = None
    
    @property
    def est_entree(self) -> bool:
        return self.type_mouvement == TypeMouvementStock.ENTREE
    
    @property
    def est_sortie(self) -> bool:
        return self.type_mouvement == TypeMouvementStock.SORTIE
    
    
    