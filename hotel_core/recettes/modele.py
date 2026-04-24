# hotel_core/recettes/modele.py
from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum


class Unite(str, Enum):
    KG = "kg"
    G = "g"
    L = "l"
    ML = "ml"
    PIECE = "piece"
    CUILLERE_CAFE = "cuillere_cafe"
    CUILLERE_SOUPE = "cuillere_soupe"
    VERRE = "verre"


class TypeRecette(str, Enum):
    PLAT = "PLAT"
    BOISSON = "BOISSON"
    DESSERT = "DESSERT"
    COCKTAIL = "COCKTAIL"
    PETIT_DEJEUNER = "PETIT_DEJEUNER"


@dataclass
class Ingredient:
    """Ingrédient d'une recette - référence un produit du module stock"""
    produit_id: str  # référence vers Produit.id dans hotel_core/stock
    quantite: float
    unite: Unite
    cout_unitaire: Optional[float] = None  # pour calcul rapide (sinon va chercher dans stock)


@dataclass
class EtapePreparation:
    ordre: int
    instruction: str
    duree_minutes: Optional[int] = None


@dataclass
class Recette:
    """Recette culinaire (plat, cocktail, dessert)"""
    id: str
    nom: str
    type_recette: TypeRecette
    ingredients: List[Ingredient]  # Liste des ingrédients nécessaires
    etapes: List[EtapePreparation]  # Étapes de préparation
    prix_vente: Optional[float] = None  # Prix de vente suggéré
    temps_preparation_minutes: int = 0
    actif: bool = True
    notes: Optional[str] = None
    
    def cout_revient(self, prix_ingredients: dict) -> float:
        """
        Calcule le coût de revient de la recette
        
        Args:
            prix_ingredients: Dictionnaire {produit_id: prix_unitaire}
        """
        total = 0.0
        for ingredient in self.ingredients:
            prix = prix_ingredients.get(ingredient.produit_id, ingredient.cout_unitaire or 0)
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
    
    