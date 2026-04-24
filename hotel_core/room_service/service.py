# hotel_core/room_service/service.py
"""
Service Room Service - Gère les commandes en chambre
Utilise la commande centrale
"""

from typing import List, Optional, Dict
from datetime import datetime
from .modele import CommandeRoom, LigneCommandeRoom, StatutCommandeRoom, TypeService

# Import du module commande centrale
from hotel_core.commande import (
    creer_commande, get_commande, changer_statut, ajouter_ligne,
    SourceCommande, StatutCommandeGlobal
)
from hotel_core.menu import get_menu_item
from hotel_core.chambres import get_chambre

_COMMANDES_ROOM: Dict[str, CommandeRoom] = {}


def creer_commande_room(
    chambre_numero: str,
    lignes: List[dict],
    client_id: str = None,
    client_nom: str = None,
    type_service: TypeService = TypeService.REPAS,
    heure_livraison: datetime = None,
    instructions: str = None
) -> dict:
    """
    Crée une commande room service
    
    Args:
        chambre_numero: Numéro de la chambre
        lignes: Liste de dict avec menu_item_id et quantite
        client_id: ID du client (optionnel)
        client_nom: Nom du client (snapshot)
        type_service: Type de service (PETIT_DEJEUNER, REPAS, etc.)
        heure_livraison: Heure de livraison souhaitée
        instructions: Instructions spéciales
    
    Returns:
        dict avec commande_core et commande_room
    """
    # Vérifier que la chambre existe
    chambre = get_chambre(chambre_numero)
    if not chambre:
        raise ValueError(f"Chambre {chambre_numero} introuvable")
    
    # Préparer les lignes pour la commande centrale
    lignes_core = []
    for ligne in lignes:
        menu_item = get_menu_item(ligne['menu_item_id'])
        if not menu_item:
            raise ValueError(f"Menu item {ligne['menu_item_id']} introuvable")
        
        lignes_core.append({
            'menu_item_id': ligne['menu_item_id'],
            'quantite': ligne['quantite'],
            'notes': ligne.get('notes', '')
        })
    
    # Créer la commande centrale
    commande_core = creer_commande(
        source=SourceCommande.ROOM_SERVICE,
        lignes=lignes_core,
        client_id=client_id,
        client_nom=client_nom,
        chambre_numero=chambre_numero,
        notes=instructions
    )
    
    # Créer la commande room service
    lignes_room = [
        LigneCommandeRoom(
            menu_item_id=l['menu_item_id'],
            quantite=l['quantite'],
            prix_unitaire=get_menu_item(l['menu_item_id']).prix,
            notes=l.get('notes')
        )
        for l in lignes_core
    ]
    
    commande_room = CommandeRoom(
        id=commande_core.id,
        chambre_numero=chambre_numero,
        client_id=client_id,
        client_nom=client_nom,
        lignes=lignes_room,
        type_service=type_service,
        heure_livraison_souhaitee=heure_livraison,
        instructions=instructions
    )
    
    _COMMANDES_ROOM[commande_room.id] = commande_room
    
    return {
        "commande_core": commande_core,
        "commande_room": commande_room
    }


def get_commande_room(commande_id: str) -> Optional[CommandeRoom]:
    """Récupère une commande room service"""
    return _COMMANDES_ROOM.get(commande_id)


def get_commandes_room(
    chambre_numero: str = None,
    statut: StatutCommandeRoom = None,
    date_debut: datetime = None,
    date_fin: datetime = None
) -> List[CommandeRoom]:
    """Liste les commandes room service avec filtres"""
    resultats = list(_COMMANDES_ROOM.values())
    
    if chambre_numero:
        resultats = [c for c in resultats if c.chambre_numero == chambre_numero]
    if statut:
        resultats = [c for c in resultats if c.statut == statut]
    if date_debut:
        resultats = [c for c in resultats if c.date_commande >= date_debut]
    if date_fin:
        resultats = [c for c in resultats if c.date_commande <= date_fin]
    
    return sorted(resultats, key=lambda x: x.date_commande, reverse=True)


def valider_commande_room(commande_id: str) -> CommandeRoom:
    """Valide une commande room service"""
    from hotel_core.commande import valider_commande
    
    commande_room = get_commande_room(commande_id)
    if not commande_room:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    valider_commande(commande_id)
    commande_room.statut = StatutCommandeRoom.VALIDEE
    
    return commande_room


def livrer_commande_room(commande_id: str) -> CommandeRoom:
    """Marque une commande comme livrée"""
    from hotel_core.commande import changer_statut, StatutCommandeGlobal
    
    commande_room = get_commande_room(commande_id)
    if not commande_room:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    changer_statut(commande_id, StatutCommandeGlobal.SERVIE)
    commande_room.statut = StatutCommandeRoom.LIVREE
    commande_room.date_livraison = datetime.now()
    
    return commande_room


def annuler_commande_room(commande_id: str) -> CommandeRoom:
    """Annule une commande room service"""
    from hotel_core.commande import annuler_commande
    
    commande_room = get_commande_room(commande_id)
    if not commande_room:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    annuler_commande(commande_id)
    commande_room.statut = StatutCommandeRoom.ANNULEE
    
    return commande_room


def commandes_room_aujourdhui() -> List[CommandeRoom]:
    """Liste les commandes room service du jour"""
    aujourdhui = datetime.now().date()
    return [
        c for c in _COMMANDES_ROOM.values()
        if c.date_commande.date() == aujourdhui
    ]


def chiffre_affaires_room(date: datetime = None) -> float:
    """Chiffre d'affaires room service"""
    from hotel_core.commande import get_commandes
    
    if date is None:
        date = datetime.now()
    
    commandes = get_commandes(source=SourceCommande.ROOM_SERVICE)
    commandes_jour = [
        c for c in commandes 
        if c.date_commande.date() == date.date()
        and c.statut == StatutCommandeGlobal.FACTUREE
    ]
    
    return sum(c.montant_final for c in commandes_jour)

