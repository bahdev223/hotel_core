# hotel_core/menu/service.py
"""
Service Menu - Gestion du catalogue POS
"""

from typing import List, Optional, Dict
from .modele import MenuItem, TypeMenu, CategorieMenu

# Stockage en mémoire (sera remplacé par Django plus tard)
_MENU_ITEMS: Dict[str, MenuItem] = {}
_CATEGORIES: Dict[str, CategorieMenu] = {}
_compteur_menu = 0
_compteur_categorie = 0


def _generer_code(prefix: str) -> str:
    global _compteur_menu
    _compteur_menu += 1
    return f"{prefix}-{_compteur_menu:03d}"


def _generer_id_categorie() -> str:
    global _compteur_categorie
    _compteur_categorie += 1
    return f"CAT-{_compteur_categorie:03d}"


# ========== CATÉGORIES ==========

def ajouter_categorie(nom: str, description: str = None, ordre: int = 0) -> CategorieMenu:
    """Ajoute une catégorie de menu"""
    categorie = CategorieMenu(
        id=_generer_id_categorie(),
        nom=nom,
        description=description,
        ordre=ordre
    )
    _CATEGORIES[categorie.id] = categorie
    return categorie


def get_categories(actif: bool = True) -> List[CategorieMenu]:
    """Liste les catégories"""
    categories = list(_CATEGORIES.values())
    if actif:
        categories = [c for c in categories if c.actif]
    return sorted(categories, key=lambda x: x.ordre)


# ========== MENU ITEMS ==========

def ajouter_menu_item(
    nom: str,
    prix: float,
    type_menu: TypeMenu,
    recette_id: str,
    code: str = None,
    categorie_id: str = None,
    description: str = None,
    options: List[str] = None
) -> MenuItem:
    """
    Ajoute un item au menu
    
    Args:
        nom: Nom de l'item
        prix: Prix de vente
        type_menu: Type de menu (PLAT, BOISSON, etc.)
        recette_id: ID de la recette associée
        code: Code unique (auto-généré si non fourni)
        categorie_id: ID de la catégorie
        description: Description
        options: Liste des options disponibles
    """
    if code is None:
        prefix = {
            TypeMenu.PLAT: "PLT",
            TypeMenu.BOISSON: "BOI",
            TypeMenu.DESSERT: "DES",
            TypeMenu.COCKTAIL: "COK",
            TypeMenu.PETIT_DEJEUNER: "PDJ",
            TypeMenu.ACCOMPAGNEMENT: "ACC",
            TypeMenu.SAUCE: "SAU"
        }.get(type_menu, "ITM")
        code = _generer_code(prefix)
    
    # Vérifier que le code est unique
    if code in _MENU_ITEMS:
        raise ValueError(f"Code {code} déjà utilisé")
    
    menu_item = MenuItem(
        id=code,
        code=code,
        nom=nom,
        prix=prix,
        type_menu=type_menu,
        recette_id=recette_id,
        categorie_id=categorie_id,
        description=description,
        options=options or []
    )
    
    _MENU_ITEMS[code] = menu_item
    return menu_item


def get_menu_item(item_id: str) -> Optional[MenuItem]:
    """Récupère un menu item par son ID/code"""
    return _MENU_ITEMS.get(item_id)


def get_menu_item_by_code(code: str) -> Optional[MenuItem]:
    """Récupère un menu item par son code"""
    return _MENU_ITEMS.get(code)


def get_menu_items(
    type_menu: Optional[TypeMenu] = None,
    categorie_id: Optional[str] = None,
    actif: Optional[bool] = None,
    disponible: Optional[bool] = None
) -> List[MenuItem]:
    """Liste les items du menu avec filtres"""
    resultats = list(_MENU_ITEMS.values())
    
    if type_menu:
        resultats = [m for m in resultats if m.type_menu == type_menu]
    if categorie_id:
        resultats = [m for m in resultats if m.categorie_id == categorie_id]
    if actif is not None:
        resultats = [m for m in resultats if m.actif == actif]
    if disponible is not None:
        resultats = [m for m in resultats if m.disponible == disponible]
    
    return sorted(resultats, key=lambda x: (x.ordre, x.nom))


def get_menu_items_by_categorie(categorie_id: str) -> List[MenuItem]:
    """Liste les items d'une catégorie"""
    return [m for m in _MENU_ITEMS.values() if m.categorie_id == categorie_id and m.actif]


def get_menu_items_by_type(type_menu: TypeMenu) -> List[MenuItem]:
    """Liste les items par type"""
    return [m for m in _MENU_ITEMS.values() if m.type_menu == type_menu and m.actif]


def menu_items_actifs() -> List[MenuItem]:
    """Liste tous les items actifs et disponibles"""
    return [m for m in _MENU_ITEMS.values() if m.actif and m.disponible]


def modifier_menu_item(
    item_id: str,
    nom: str = None,
    prix: float = None,
    description: str = None,
    categorie_id: str = None,
    ordre: int = None,
    options: List[str] = None
) -> MenuItem:
    """Modifie un item du menu"""
    item = get_menu_item(item_id)
    if not item:
        raise ValueError(f"Menu item {item_id} introuvable")
    
    if nom:
        item.nom = nom
    if prix is not None:
        item.prix = prix
    if description is not None:
        item.description = description
    if categorie_id is not None:
        item.categorie_id = categorie_id
    if ordre is not None:
        item.ordre = ordre
    if options is not None:
        item.options = options
    
    return item


def supprimer_menu_item(item_id: str) -> bool:
    """Supprime un item du menu"""
    if item_id in _MENU_ITEMS:
        del _MENU_ITEMS[item_id]
        return True
    return False


def activer_menu_item(item_id: str) -> MenuItem:
    """Active un item du menu"""
    item = get_menu_item(item_id)
    if not item:
        raise ValueError(f"Menu item {item_id} introuvable")
    item.actif = True
    return item


def desactiver_menu_item(item_id: str) -> MenuItem:
    """Désactive un item du menu"""
    item = get_menu_item(item_id)
    if not item:
        raise ValueError(f"Menu item {item_id} introuvable")
    item.actif = False
    return item


def mettre_a_jour_disponibilite(item_id: str, disponible: bool) -> MenuItem:
    """Met à jour la disponibilité d'un item (rupture de stock)"""
    item = get_menu_item(item_id)
    if not item:
        raise ValueError(f"Menu item {item_id} introuvable")
    item.disponible = disponible
    return item


def incrementer_popularite(item_id: str) -> MenuItem:
    """Incrémente le compteur de popularité (quand un item est commandé)"""
    item = get_menu_item(item_id)
    if not item:
        raise ValueError(f"Menu item {item_id} introuvable")
    item.popularite += 1
    return item


def get_menu_structure() -> dict:
    """
    Retourne la structure complète du menu (catégories → items)
    Utile pour l'affichage POS
    """
    categories = get_categories(actif=True)
    items_actifs = menu_items_actifs()
    
    structure = {}
    
    # Items sans catégorie
    structure["Sans catégorie"] = [m for m in items_actifs if not m.categorie_id]
    
    # Items par catégorie
    for cat in categories:
        structure[cat.nom] = [m for m in items_actifs if m.categorie_id == cat.id]
    
    return structure


def get_popularite() -> List[dict]:
    """Retourne le top des items les plus populaires"""
    items = list(_MENU_ITEMS.values())
    items_sorted = sorted(items, key=lambda x: x.popularite, reverse=True)
    
    return [
        {
            "id": item.id,
            "nom": item.nom,
            "popularite": item.popularite,
            "prix": item.prix
        }
        for item in items_sorted[:10]
    ]
    
    
    