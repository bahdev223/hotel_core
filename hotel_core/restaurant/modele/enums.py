# hotel_core/restaurant/modele/enums.py
from enum import Enum


class StatutTable(str, Enum):
    """Statut d'une table"""
    LIBRE = "LIBRE"
    OCCUPEE = "OCCUPEE"
    RESERVEE = "RESERVEE"
    EN_ATTENTE = "EN_ATTENTE"


class StatutCommande(str, Enum):
    """Statut d'une commande"""
    EN_ATTENTE = "EN_ATTENTE"
    EN_PREPARATION = "EN_PREPARATION"
    SERVI = "SERVI"
    FACTURE = "FACTURE"
    ANNULE = "ANNULE"


class TypeCommande(str, Enum):
    """Type de commande"""
    SUR_PLACE = "SUR_PLACE"
    EMPORTER = "EMPORTER"
    LIVRAISON = "LIVRAISON"
    ROOM_SERVICE = "ROOM_SERVICE"


class CategorieProduit(str, Enum):
    """Catégorie de produit"""
    BOISSON = "BOISSON"
    PLAT = "PLAT"
    ENTREE = "ENTREE"
    DESSERT = "DESSERT"
    ACCOMPAGNEMENT = "ACCOMPAGNEMENT"
    SAUCE = "SAUCE"
    AUTRE = "AUTRE"


class UniteProduit(str, Enum):
    """Unité de mesure"""
    PIECE = "pièce"
    KG = "kg"
    G = "g"
    L = "l"
    ML = "ml"
    BOUTEILLE = "bouteille"
    PLAT = "plat"


class TypeMouvementStock(str, Enum):
    """Type de mouvement de stock"""
    ENTREE = "ENTREE"
    SORTIE = "SORTIE"
    INVENTAIRE = "INVENTAIRE"


class RaisonMouvementStock(str, Enum):
    """Raison du mouvement de stock"""
    ACHAT = "ACHAT"
    COMMANDE = "COMMANDE"
    PERTE = "PERTE"
    CASSE = "CASSE"
    INVENTAIRE = "INVENTAIRE"
    RETOUR = "RETOUR"


class TypeRecette(str, Enum):
    """Type de recette"""
    PLAT = "PLAT"
    BOISSON = "BOISSON"
    DESSERT = "DESSERT"
    COCKTAIL = "COCKTAIL"
    PETIT_DEJEUNER = "PETIT_DEJEUNER"
    ACCOMPAGNEMENT = "ACCOMPAGNEMENT"


class UniteIngredient(str, Enum):
    """Unité pour les ingrédients"""
    KG = "kg"
    G = "g"
    L = "l"
    ML = "ml"
    PIECE = "pièce"
    CUILLERE_CAFE = "cuillère à café"
    CUILLERE_SOUPE = "cuillère à soupe"
    VERRE = "verre"
    BOUTEILLE = "bouteille"
    
    