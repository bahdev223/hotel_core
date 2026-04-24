# hotel_core/production/service.py
"""
Service de production - Moteur cuisine
C'est le SEUL module qui peut consommer le stock
"""

from typing import List, Optional, Dict
from datetime import datetime

from .modele import Preparation, PosteCuisine, StatutPreparation, ProductionLog

# Stockage en mémoire
_PREPARATIONS: Dict[str, Preparation] = {}
_LOGS: List[ProductionLog] = []
_compteur_preparations = 0


def _generer_id_preparation() -> str:
    global _compteur_preparations
    _compteur_preparations += 1
    return f"PREP-{_compteur_preparations:04d}"


def _get_recette_service():
    from hotel_core.recettes import get_recette
    return get_recette


def _get_menu_service():
    from hotel_core.menu import get_menu_item
    return get_menu_item


def _get_stock_service():
    from hotel_core.stock import sortie_stock, RaisonMouvement
    return {'sortie': sortie_stock, 'RaisonMouvement': RaisonMouvement}


def _determiner_poste(type_menu) -> PosteCuisine:
    from hotel_core.menu import TypeMenu
    
    mapping = {
        TypeMenu.PLAT: PosteCuisine.CUISINE,
        TypeMenu.BOISSON: PosteCuisine.BAR,
        TypeMenu.COCKTAIL: PosteCuisine.BAR,
        TypeMenu.DESSERT: PosteCuisine.PATISSERIE,
    }
    return mapping.get(type_menu, PosteCuisine.CUISINE)


def creer_preparations(commande_id: str, lignes: List[dict]) -> List[Preparation]:
    """Crée les préparations à partir des lignes de commande"""
    get_menu = _get_menu_service()
    get_recette = _get_recette_service()
    
    preparations = []
    
    for ligne in lignes:
        menu_item = get_menu(ligne['menu_item_id'])
        if not menu_item:
            continue
        
        recette = get_recette(menu_item.recette_id)
        if not recette:
            continue
        
        preparation = Preparation(
            id=_generer_id_preparation(),
            commande_id=commande_id,
            menu_item_id=menu_item.id,
            menu_item_nom=menu_item.nom,
            recette_id=menu_item.recette_id,
            quantite=ligne['quantite'],
            poste=_determiner_poste(menu_item.type_menu),
            notes=ligne.get('notes')
        )
        
        _PREPARATIONS[preparation.id] = preparation
        preparations.append(preparation)
    
    return preparations


def get_preparations() -> List[Preparation]:
    return list(_PREPARATIONS.values())


def get_preparation(preparation_id: str) -> Optional[Preparation]:
    return _PREPARATIONS.get(preparation_id)


def get_preparations_by_commande(commande_id: str) -> List[Preparation]:
    return [p for p in _PREPARATIONS.values() if p.commande_id == commande_id]


def get_preparations_by_poste(poste: PosteCuisine, statut: StatutPreparation = None) -> List[Preparation]:
    resultats = [p for p in _PREPARATIONS.values() if p.poste == poste]
    if statut:
        resultats = [p for p in resultats if p.statut == statut]
    return sorted(resultats, key=lambda x: x.date_creation)


def get_preparations_en_attente() -> List[Preparation]:
    return [p for p in _PREPARATIONS.values() if p.statut == StatutPreparation.EN_ATTENTE]


def commencer_preparation(preparation_id: str, utilisateur: str) -> Preparation:
    preparation = _PREPARATIONS.get(preparation_id)
    if not preparation:
        raise ValueError(f"Préparation {preparation_id} introuvable")
    
    if preparation.statut != StatutPreparation.EN_ATTENTE:
        raise ValueError(f"Préparation déjà {preparation.statut.value}")
    
    preparation.statut = StatutPreparation.EN_COURS
    preparation.date_debut = datetime.now()
    
    return preparation


def terminer_preparation(preparation_id: str, utilisateur: str) -> Preparation:
    """Termine la préparation et CONSOMME LE STOCK"""
    preparation = _PREPARATIONS.get(preparation_id)
    if not preparation:
        raise ValueError(f"Préparation {preparation_id} introuvable")
    
    if preparation.statut == StatutPreparation.TERMINE:
        raise ValueError("Préparation déjà terminée")
    
    get_recette = _get_recette_service()
    stock = _get_stock_service()
    
    recette = get_recette(preparation.recette_id)
    if not recette:
        raise ValueError(f"Recette {preparation.recette_id} introuvable")
    
    for ingredient in recette.ingredients:
        quantite_totale = ingredient.quantite * preparation.quantite
        
        try:
            stock['sortie'](
                produit_id=ingredient.produit_id,
                quantite=quantite_totale,
                raison=stock['RaisonMouvement'].RESTAURANT,
                reference=preparation.commande_id,
                notes=f"Préparation {preparation.id} - {preparation.menu_item_nom}"
            )
        except ValueError as e:
            preparation.statut = StatutPreparation.ANNULE
            raise ValueError(f"Stock insuffisant pour {preparation.menu_item_nom}: {str(e)}")
    
    preparation.statut = StatutPreparation.TERMINE
    preparation.date_fin = datetime.now()
    
    return preparation


def annuler_preparation(preparation_id: str, utilisateur: str, raison: str = None) -> Preparation:
    preparation = _PREPARATIONS.get(preparation_id)
    if not preparation:
        raise ValueError(f"Préparation {preparation_id} introuvable")
    
    if preparation.statut == StatutPreparation.TERMINE:
        raise ValueError("Préparation déjà terminée")
    
    preparation.statut = StatutPreparation.ANNULE
    return preparation


def production_possible(commande_id: str) -> dict:
    """Vérifie si une commande peut être produite"""
    get_recette = _get_recette_service()
    stock = _get_stock_service()
    
    preparations = get_preparations_by_commande(commande_id)
    manques = []
    
    for preparation in preparations:
        if preparation.statut == StatutPreparation.ANNULE:
            continue
            
        recette = get_recette(preparation.recette_id)
        if not recette:
            manques.append(f"Recette {preparation.recette_id} introuvable")
            continue
        
        for ingredient in recette.ingredients:
            quantite_totale = ingredient.quantite * preparation.quantite
            try:
                stock['sortie'](
                    produit_id=ingredient.produit_id,
                    quantite=quantite_totale,
                    raison="VERIFICATION",
                    reference="CHECK"
                )
            except ValueError as e:
                manques.append(f"{preparation.menu_item_nom}: {str(e)}")
    
    return {"possible": len(manques) == 0, "manques": manques}


def statistiques_production(date: datetime = None) -> dict:
    if date is None:
        date = datetime.now()
    
    preparations = [p for p in _PREPARATIONS.values() 
                   if p.date_creation.date() == date.date()]
    
    total = len(preparations)
    terminees = len([p for p in preparations if p.statut == StatutPreparation.TERMINE])
    en_cours = len([p for p in preparations if p.statut == StatutPreparation.EN_COURS])
    annulees = len([p for p in preparations if p.statut == StatutPreparation.ANNULE])
    
    temps_moyen = 0
    for p in preparations:
        if p.date_debut and p.date_fin:
            temps_moyen += (p.date_fin - p.date_debut).total_seconds() / 60
    
    temps_moyen = temps_moyen / terminees if terminees > 0 else 0
    
    par_poste = {}
    for poste in PosteCuisine:
        count = len([p for p in preparations if p.poste == poste])
        if count > 0:
            par_poste[poste.value] = count
    
    return {
        "date": date.date(),
        "total_preparations": total,
        "terminees": terminees,
        "en_cours": en_cours,
        "annulees": annulees,
        "temps_moyen_preparation": round(temps_moyen, 1),
        "par_poste": par_poste
    }
    
    