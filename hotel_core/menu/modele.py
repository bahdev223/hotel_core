# hotel_core/menu/modele.py
"""
Modèle Menu - Ce que le client voit (POS)
Chaque menu item est lié à une recette pour la production
"""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum


class TypeMenu(str, Enum):
    """Type de menu item"""
    PLAT = "PLAT"
    BOISSON = "BOISSON"
    DESSERT = "DESSERT"
    COCKTAIL = "COCKTAIL"
    PETIT_DEJEUNER = "PETIT_DEJEUNER"
    ACCOMPAGNEMENT = "ACCOMPAGNEMENT"
    SAUCE = "SAUCE"


@dataclass
class CategorieMenu:
    """Catégorie pour organiser le menu (ex: Burgers, Pizzas, Salades)"""
    id: str
    nom: str
    description: Optional[str] = None
    ordre: int = 0
    actif: bool = True


@dataclass
class MenuItem:
    """
    Menu item - Ce que le client voit et commande
    
    Le menu item est lié à une recette qui définit comment le produire.
    C'est la séparation entre la VENTE (menu) et la PRODUCTION (recette).
    """
    id: str
    code: str                    # Code unique (ex: "BUR-001")
    nom: str
    prix: float
    type_menu: TypeMenu
    recette_id: str              # 🔥 Lien vers la recette de fabrication
    
    # Organisation
    categorie_id: Optional[str] = None
    ordre: int = 0
    
    # Description et image
    description: Optional[str] = None
    image_url: Optional[str] = None
    
    # Disponibilité
    actif: bool = True
    disponible: bool = True      # Disponible aujourd'hui (gestion des ruptures)
    
    # Options (pour personnalisation)
    options: List[str] = field(default_factory=list)  # ["supplément fromage", "sans oignon"]
    
    # Métadonnées
    popularite: int = 0          # Nombre de commandes (pour analytics)
    temps_preparation_moyen: int = 0  # Minutes
    
    def __str__(self) -> str:
        return f"{self.code} - {self.nom} ({self.prix} FCFA)"
    
    @property
    def est_disponible(self) -> bool:
        return self.actif and self.disponible
    
    