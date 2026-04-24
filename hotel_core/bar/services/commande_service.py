# hotel_core/bar/services/commande_service.py
"""
Service pour les commandes du bar
"""

from typing import List, Optional, Dict
from datetime import datetime
from ..modele import CommandeBar, LigneCommandeBar, StatutCommandeBar, TypeCommandeBar

# Import du module commande centrale
from hotel_core.commande import (
    creer_commande, get_commande, changer_statut, ajouter_ligne,
    SourceCommande, StatutCommandeGlobal
)
from hotel_core.menu import get_menu_item

_COMMANDES_BAR: Dict[str, CommandeBar] = {}


def creer_commande_bar(
    table_numero: str,
    lignes: List[dict],
    serveur_id: str = None,
    client_id: str = None,
    client_nom: str = None,
    notes: str = None
) -> dict:
    """
    Crée une commande pour une table du bar
    """
    # Préparer les lignes pour la commande centrale
    lignes_core = []
    for ligne in lignes:
        lignes_core.append({
            'menu_item_id': ligne['menu_item_id'],
            'quantite': ligne['quantite'],
            'notes': ligne.get('notes', '')
        })
    
    commande = creer_commande(
        source=SourceCommande.BAR,
        lignes=lignes_core,
        client_id=client_id,
        client_nom=client_nom,
        table_numero=table_numero,
        serveur_id=serveur_id,
        notes=notes
    )
    
    return {
        "commande": commande
    }


def get_commande_bar(commande_id: str):
    """Récupère une commande bar"""
    return get_commande(commande_id)


def lister_commandes_bar(
    statut: Optional[StatutCommandeBar] = None,
    type_commande: Optional[TypeCommandeBar] = None
):
    """Liste les commandes bar"""
    from hotel_core.commande import get_commandes
    
    commandes = get_commandes(source=SourceCommande.BAR)
    
    if statut:
        commandes = [c for c in commandes if c.statut.value == statut.value]
    
    return commandes


def changer_statut_commande_bar(commande_id: str, nouveau_statut: StatutCommandeBar):
    """Change le statut d'une commande bar"""
    from hotel_core.commande import changer_statut
    
    mapping = {
        StatutCommandeBar.EN_ATTENTE: StatutCommandeGlobal.EN_ATTENTE,
        StatutCommandeBar.EN_PREPARATION: StatutCommandeGlobal.EN_PREPARATION,
        StatutCommandeBar.SERVI: StatutCommandeGlobal.SERVIE,
        StatutCommandeBar.FACTURE: StatutCommandeGlobal.FACTUREE,
        StatutCommandeBar.ANNULE: StatutCommandeGlobal.ANNULEE,
    }
    
    statut_global = mapping.get(nouveau_statut, StatutCommandeGlobal.EN_ATTENTE)
    return changer_statut(commande_id, statut_global)


def annuler_commande_bar(commande_id: str):
    """Annule une commande bar"""
    from hotel_core.commande import annuler_commande
    return annuler_commande(commande_id)


def commandes_en_cours() -> List:
    """Liste les commandes bar en cours"""
    from hotel_core.commande import get_commandes, SourceCommande, StatutCommandeGlobal
    
    commandes = get_commandes(source=SourceCommande.BAR)
    return [
        c for c in commandes 
        if c.statut not in [StatutCommandeGlobal.FACTUREE, StatutCommandeGlobal.ANNULEE]
    ]


def get_commande_table_bar(table_numero: str):
    """Récupère la commande en cours d'une table"""
    from hotel_core.commande import get_commandes
    
    commandes = get_commandes(source=SourceCommande.BAR)
    for commande in commandes:
        if commande.table_numero == table_numero:
            return commande
    return None


def valider_commande_table_bar(table_numero: str) -> dict:
    """Valide la commande d'une table"""
    commande = get_commande_table_bar(table_numero)
    if commande:
        commande = changer_statut(commande.id, StatutCommandeGlobal.VALIDEE)
    return {"commande": commande}


def servir_table_bar(table_numero: str) -> dict:
    """Sert la commande à une table"""
    commande = get_commande_table_bar(table_numero)
    if commande:
        commande = changer_statut(commande.id, StatutCommandeGlobal.SERVIE)
    return {"commande": commande}


def ajouter_ligne_commande_bar(table_numero: str, menu_item_id: str, quantite: int, notes: str = None) -> dict:
    """Ajoute une ligne à la commande en cours d'une table"""
    commande = get_commande_table_bar(table_numero)
    if commande:
        commande = ajouter_ligne(commande.id, menu_item_id, quantite, notes)
    return {"commande": commande}


