# hotel_core/commande/service.py
"""
Service central de gestion des commandes
"""

from typing import List, Optional, Dict
from datetime import datetime
from decimal import Decimal

from .modele import (
    Commande, LigneCommande, SourceCommande, 
    StatutCommandeGlobal, ModePaiement
)

# Stockage en mémoire (sera remplacé par Django plus tard)
_COMMANDES: Dict[str, Commande] = {}
_compteur_commandes = 0


def _generer_id_commande() -> str:
    global _compteur_commandes
    _compteur_commandes += 1
    return f"CMD-{_compteur_commandes:04d}"


def _get_menu_service():
    """Lazy import du service menu"""
    from hotel_core.menu import get_menu_item
    return get_menu_item


def creer_commande(
    source: SourceCommande,
    lignes: List[dict],
    client_id: Optional[str] = None,
    client_nom: Optional[str] = None,
    chambre_numero: Optional[str] = None,
    table_numero: Optional[str] = None,
    serveur_id: Optional[str] = None,
    notes: Optional[str] = None
) -> Commande:
    """
    Crée une commande centrale
    
    Args:
        source: Source de la commande (RESTAURANT, BAR, ROOM_SERVICE...)
        lignes: Liste de dict avec menu_item_id et quantite
        client_id: ID du client (optionnel)
        client_nom: Nom du client (snapshot)
        chambre_numero: Numéro de chambre (room service)
        table_numero: Numéro de table (restaurant)
        serveur_id: ID du serveur
        notes: Notes générales
    """
    get_menu = _get_menu_service()
    
    lignes_commande = []
    
    for ligne in lignes:
        menu_item = get_menu(ligne['menu_item_id'])
        if not menu_item:
            raise ValueError(f"Menu item {ligne['menu_item_id']} introuvable")
        
        lignes_commande.append(
            LigneCommande(
                menu_item_id=ligne['menu_item_id'],
                quantite=ligne['quantite'],
                prix_unitaire=menu_item.prix,
                notes=ligne.get('notes')
            )
        )
    
    commande = Commande(
        id=_generer_id_commande(),
        source=source,
        lignes=lignes_commande,
        client_id=client_id,
        client_nom=client_nom,
        chambre_numero=chambre_numero,
        table_numero=table_numero,
        serveur_id=serveur_id,
        notes=notes
    )
    
    _COMMANDES[commande.id] = commande
    
    return commande


def get_commande(commande_id: str) -> Optional[Commande]:
    """Récupère une commande par son ID"""
    return _COMMANDES.get(commande_id)


def get_commandes(
    source: Optional[SourceCommande] = None,
    statut: Optional[StatutCommandeGlobal] = None,
    client_id: Optional[str] = None,
    date_debut: Optional[datetime] = None,
    date_fin: Optional[datetime] = None
) -> List[Commande]:
    """Liste les commandes avec filtres"""
    resultats = list(_COMMANDES.values())
    
    if source:
        resultats = [c for c in resultats if c.source == source]
    if statut:
        resultats = [c for c in resultats if c.statut == statut]
    if client_id:
        resultats = [c for c in resultats if c.client_id == client_id]
    if date_debut:
        resultats = [c for c in resultats if c.date_commande >= date_debut]
    if date_fin:
        resultats = [c for c in resultats if c.date_commande <= date_fin]
    
    return sorted(resultats, key=lambda x: x.date_commande, reverse=True)


def get_commandes_by_source(source: SourceCommande) -> List[Commande]:
    """Récupère les commandes par source"""
    return [c for c in _COMMANDES.values() if c.source == source]


def get_commandes_by_client(client_id: str) -> List[Commande]:
    """Récupère les commandes d'un client"""
    return [c for c in _COMMANDES.values() if c.client_id == client_id]


def get_commandes_en_cours() -> List[Commande]:
    """Récupère les commandes en cours (non terminées et non annulées)"""
    return [
        c for c in _COMMANDES.values()
        if c.statut not in [StatutCommandeGlobal.FACTUREE, StatutCommandeGlobal.ANNULEE]
    ]


def ajouter_ligne(commande_id: str, menu_item_id: str, quantite: int, notes: str = None) -> Commande:
    """Ajoute une ligne à une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    if not commande.peut_etre_modifiee:
        raise ValueError(f"Commande en statut {commande.statut.value}, ne peut pas être modifiée")
    
    get_menu = _get_menu_service()
    menu_item = get_menu(menu_item_id)
    if not menu_item:
        raise ValueError(f"Menu item {menu_item_id} introuvable")
    
    ligne = LigneCommande(
        menu_item_id=menu_item_id,
        quantite=quantite,
        prix_unitaire=menu_item.prix,
        notes=notes
    )
    
    commande.lignes.append(ligne)
    commande.montant_total = sum(l.montant for l in commande.lignes)
    commande.montant_final = commande.montant_total - commande.montant_remise
    
    return commande


def supprimer_ligne(commande_id: str, index: int) -> Commande:
    """Supprime une ligne d'une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    if not commande.peut_etre_modifiee:
        raise ValueError(f"Commande en statut {commande.statut.value}, ne peut pas être modifiée")
    
    if 0 <= index < len(commande.lignes):
        commande.lignes.pop(index)
        commande.montant_total = sum(l.montant for l in commande.lignes)
        commande.montant_final = commande.montant_total - commande.montant_remise
    
    return commande


def changer_statut(commande_id: str, nouveau_statut: StatutCommandeGlobal) -> Commande:
    """Change le statut d'une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    commande.statut = nouveau_statut
    
    # Mettre à jour les dates spécifiques
    if nouveau_statut == StatutCommandeGlobal.VALIDEE and not commande.date_validation:
        commande.date_validation = datetime.now()
    elif nouveau_statut == StatutCommandeGlobal.FACTUREE and not commande.date_facturation:
        commande.date_facturation = datetime.now()
    
    return commande


def valider_commande(commande_id: str) -> Commande:
    """Valide une commande (envoie en production)"""
    return changer_statut(commande_id, StatutCommandeGlobal.VALIDEE)


def annuler_commande(commande_id: str) -> Commande:
    """Annule une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    if commande.statut == StatutCommandeGlobal.FACTUREE:
        raise ValueError("Commande déjà facturée, ne peut pas être annulée")
    
    return changer_statut(commande_id, StatutCommandeGlobal.ANNULEE)


def terminer_commande(commande_id: str) -> Commande:
    """Termine une commande (prête à être servie)"""
    return changer_statut(commande_id, StatutCommandeGlobal.PRETE)


def appliquer_remise(commande_id: str, montant_remise: float) -> Commande:
    """Applique une remise sur la commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    if not commande.peut_etre_modifiee:
        raise ValueError(f"Commande en statut {commande.statut.value}, ne peut pas être modifiée")
    
    commande.montant_remise = montant_remise
    commande.montant_final = commande.montant_total - commande.montant_remise
    
    return commande


def enregistrer_paiement(
    commande_id: str, 
    mode_paiement: ModePaiement,
    caissier_id: str = None
) -> Commande:
    """Enregistre le paiement d'une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    commande.mode_paiement = mode_paiement
    commande.caissier_id = caissier_id
    commande.statut = StatutCommandeGlobal.FACTUREE
    commande.date_facturation = datetime.now()
    
    return commande


def commandes_par_source(date: datetime = None) -> Dict[str, int]:
    """Statistiques des commandes par source"""
    if date is None:
        date = datetime.now()
    
    commandes_jour = [c for c in _COMMANDES.values() 
                     if c.date_commande.date() == date.date()]
    
    resultats = {}
    for source in SourceCommande:
        count = len([c for c in commandes_jour if c.source == source])
        if count > 0:
            resultats[source.value] = count
    
    return resultats


def chiffre_affaires_global(date: datetime = None) -> float:
    """Calcule le chiffre d'affaires global"""
    if date is None:
        date = datetime.now()
    
    commandes_facturees = [
        c for c in _COMMANDES.values()
        if c.statut == StatutCommandeGlobal.FACTUREE
        and c.date_facturation.date() == date.date()
    ]
    
    return sum(c.montant_final for c in commandes_facturees)

# hotel_core/commande/service.py (ajouter cette fonction)

def ajouter_ligne(commande_id: str, menu_item_id: str, quantite: int, notes: str = None) -> Commande:
    """Ajoute une ligne à une commande"""
    from hotel_core.menu import get_menu_item
    
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    if not commande.peut_etre_modifiee:
        raise ValueError(f"Commande en statut {commande.statut.value}, ne peut pas être modifiée")
    
    menu_item = get_menu_item(menu_item_id)
    if not menu_item:
        raise ValueError(f"Menu item {menu_item_id} introuvable")
    
    ligne = LigneCommande(
        menu_item_id=menu_item_id,
        quantite=quantite,
        prix_unitaire=menu_item.prix,
        notes=notes
    )
    
    commande.lignes.append(ligne)
    commande.montant_total = sum(l.montant for l in commande.lignes)
    commande.montant_final = commande.montant_total - commande.montant_remise
    
    return commande

# hotel_core/commande/service.py (ajouter cette fonction)

def calculer_montant_total(commande_id: str) -> float:
    """Recalcule et met à jour le montant total d'une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    montant_total = sum(l.montant for l in commande.lignes)
    commande.montant_total = montant_total
    commande.montant_final = montant_total - commande.montant_remise
    
    return commande.montant_total


