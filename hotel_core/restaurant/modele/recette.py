# hotel_core/restaurant/modele/recette.py
from dataclasses import dataclass, field
from typing import Optional, List, Dict

from hotel_core.restaurant.modele import ProduitRestaurant
from .enums import TypeRecette, UniteIngredient


@dataclass
class Ingredient:
    """Ingrédient d'une recette - référence un produit du restaurant"""
    produit_id: str
    quantite: float
    unite: UniteIngredient
    cout_unitaire: Optional[float] = None


@dataclass
class EtapePreparation:
    """Étape de préparation d'une recette"""
    ordre: int
    instruction: str
    duree_minutes: Optional[int] = None


@dataclass
class Recette:
    """Recette culinaire du restaurant"""
    id: str
    nom: str
    type_recette: TypeRecette
    ingredients: List[Ingredient] = field(default_factory=list)
    etapes: List[EtapePreparation] = field(default_factory=list)
    prix_vente: Optional[float] = None
    temps_preparation_minutes: int = 0
    actif: bool = True
    notes: Optional[str] = None
    
    def cout_revient(self, produits: Dict[str, 'ProduitRestaurant']) -> float:
        """Calcule le coût de revient de la recette"""
        total = 0.0
        for ingredient in self.ingredients:
            produit = produits.get(ingredient.produit_id)
            if produit:
                prix = ingredient.cout_unitaire or produit.prix_achat
                total += ingredient.quantite * prix
        return total
    
    def marge(self, cout: float) -> float:
        """Calcule la marge"""
        if self.prix_vente is None:
            return 0.0
        return self.prix_vente - cout
    
    def marge_pourcentage(self, cout: float) -> float:
        """Calcule la marge en pourcentage"""
        if not self.prix_vente or self.prix_vente <= 0:
            return 0.0
        return ((self.prix_vente - cout) / self.prix_vente) * 100
    
    