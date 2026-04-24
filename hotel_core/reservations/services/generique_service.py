# hotel_core/reservations/services/generique_service.py
from typing import List, Optional, Union
from ..modele import Reservation, TypeReservation
from .chambres_service import (
    _RESERVATIONS as CHAMBRES_RESERVATIONS,
    get_reservation_chambre,
    lister_reservations_chambres,
    supprimer_reservation_chambre
)
from .evenements_service import (
    _RESERVATIONS_EVENTS,
    get_reservation_evenement,
    lister_reservations_evenements,
    supprimer_reservation_evenement
)

def get_reservation(reservation_id: str) -> Optional[Reservation]:
    """Récupère une réservation (chambre ou événement) par son ID"""
    # Chercher dans les chambres
    chambre = get_reservation_chambre(reservation_id)
    if chambre:
        return chambre
    
    # Chercher dans les événements
    evenement = get_reservation_evenement(reservation_id)
    if evenement:
        return evenement
    
    return None

def lister_toutes_reservations() -> List[Reservation]:
    """Liste toutes les réservations (chambres + événements)"""
    chambres = lister_reservations_chambres()
    evenements = lister_reservations_evenements()
    return chambres + evenements  # type: ignore

def lister_reservations_par_type(type_res: TypeReservation) -> List[Reservation]:
    """Liste les réservations par type"""
    if type_res == TypeReservation.CHAMBRE:
        return lister_reservations_chambres()  # type: ignore
    else:
        return lister_reservations_evenements()  # type: ignore

def supprimer_reservation(reservation_id: str) -> bool:
    """Supprime une réservation (chambre ou événement)"""
    # Essayer de supprimer des chambres
    if supprimer_reservation_chambre(reservation_id):
        return True
    
    # Essayer de supprimer des événements
    if supprimer_reservation_evenement(reservation_id):
        return True
    
    return False

def compter_reservations() -> dict:
    """Compte le nombre de réservations par type"""
    return {
        'chambres': len(lister_reservations_chambres()),
        'evenements': len(lister_reservations_evenements()),
        'total': len(lister_reservations_chambres()) + len(lister_reservations_evenements())
    }
    
    
    