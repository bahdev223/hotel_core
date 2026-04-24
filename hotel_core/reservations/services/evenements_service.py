# hotel_core/reservations/services/evenements_service.py
from typing import List, Optional
from datetime import datetime
from decimal import Decimal
from ..modele import (
    ReservationEvenement, StatutReservationEvenement, 
    TypeEvenement, LigneOptionEvenement
)

_RESERVATIONS_EVENTS: List[ReservationEvenement] = []
_SALLES_SERVICE = None
_OPTIONS_SERVICE = None

def _get_salles_service():
    """Récupère le service salles (injection lazy)"""
    global _SALLES_SERVICE
    if _SALLES_SERVICE is None:
        from .salles_service import get_salle, lister_salles
        _SALLES_SERVICE = {
            'get': get_salle,
            'lister': lister_salles
        }
    return _SALLES_SERVICE

def _get_options_service():
    """Récupère le service options (injection lazy)"""
    global _OPTIONS_SERVICE
    if _OPTIONS_SERVICE is None:
        from .options_service import get_option
        _OPTIONS_SERVICE = {'get': get_option}
    return _OPTIONS_SERVICE

def reserver_evenement(reservation: ReservationEvenement) -> ReservationEvenement:
    """Réserve un événement"""
    salles = _get_salles_service()
    
    # Vérifier que toutes les salles existent et sont disponibles
    for salle_id in reservation.salles:
        salle = salles['get'](salle_id)
        if not salle:
            raise ValueError(f"Salle {salle_id} introuvable")
        
        if not salle_disponible(salle_id, reservation.date_debut, reservation.date_fin):
            raise ValueError(f"Salle {salle_id} non disponible sur cette période")
    
    # Calculer le prix total des salles
    prix_salles = sum(salles['get'](sid).prix_location for sid in reservation.salles)
    reservation.calculer_montant(prix_salles)
    
    _RESERVATIONS_EVENTS.append(reservation)
    return reservation

def get_reservation_evenement(reservation_id: str) -> Optional[ReservationEvenement]:
    """Récupère une réservation d'événement"""
    for reservation in _RESERVATIONS_EVENTS:
        if reservation.id == reservation_id:
            return reservation
    return None

def lister_reservations_evenements(
    statut: Optional[StatutReservationEvenement] = None,
    type_evenement: Optional[TypeEvenement] = None,
    client_id: Optional[str] = None,
    date_debut: Optional[datetime] = None,
    date_fin: Optional[datetime] = None
) -> List[ReservationEvenement]:
    """Liste les réservations d'événements avec filtres"""
    resultats = _RESERVATIONS_EVENTS.copy()
    
    if statut:
        resultats = [r for r in resultats if r.statut == statut]
    if type_evenement:
        resultats = [r for r in resultats if r.type_evenement == type_evenement]
    if client_id:
        resultats = [r for r in resultats if r.client_id == client_id]
    if date_debut:
        resultats = [r for r in resultats if r.date_debut >= date_debut]
    if date_fin:
        resultats = [r for r in resultats if r.date_fin <= date_fin]
    
    return resultats

def salle_disponible(salle_id: str, date_debut: datetime, date_fin: datetime) -> bool:
    """Vérifie si une salle est disponible sur une période"""
    for reservation in _RESERVATIONS_EVENTS:
        if salle_id not in reservation.salles:
            continue
        if reservation.statut == StatutReservationEvenement.ANNULEE:
            continue
        if not (date_fin <= reservation.date_debut or date_debut >= reservation.date_fin):
            return False
    return True

def salles_disponibles(date_debut: datetime, date_fin: datetime) -> List[str]:
    """Liste les IDs des salles disponibles sur une période"""
    salles_occupees = set()
    
    for reservation in _RESERVATIONS_EVENTS:
        if reservation.statut == StatutReservationEvenement.ANNULEE:
            continue
        if not (date_fin <= reservation.date_debut or date_debut >= reservation.date_fin):
            for salle_id in reservation.salles:
                salles_occupees.add(salle_id)
    
    salles = _get_salles_service()
    toutes_salles = salles['lister']()
    
    return [s.id for s in toutes_salles if s.id not in salles_occupees and s.actif]

def annuler_reservation_evenement(reservation_id: str) -> ReservationEvenement:
    """Annule une réservation d'événement"""
    reservation = get_reservation_evenement(reservation_id)
    if not reservation:
        raise ValueError(f"Réservation événement {reservation_id} introuvable")
    
    if reservation.statut == StatutReservationEvenement.ANNULEE:
        raise ValueError("Réservation déjà annulée")
    
    reservation.statut = StatutReservationEvenement.ANNULEE
    return reservation

def confirmer_reservation_evenement(reservation_id: str) -> ReservationEvenement:
    """Confirme une réservation d'événement"""
    reservation = get_reservation_evenement(reservation_id)
    if not reservation:
        raise ValueError(f"Réservation événement {reservation_id} introuvable")
    
    if reservation.statut != StatutReservationEvenement.EN_ATTENTE:
        raise ValueError("Seules les réservations en attente peuvent être confirmées")
    
    reservation.statut = StatutReservationEvenement.CONFIRMEE
    return reservation

def terminer_reservation_evenement(reservation_id: str) -> ReservationEvenement:
    """Termine une réservation d'événement"""
    reservation = get_reservation_evenement(reservation_id)
    if not reservation:
        raise ValueError(f"Réservation événement {reservation_id} introuvable")
    
    reservation.statut = StatutReservationEvenement.TERMINEE
    return reservation

def evenements_aujourdhui() -> List[ReservationEvenement]:
    """Liste les événements qui ont lieu aujourd'hui"""
    aujourdhui = datetime.now().date()
    return [
        r for r in _RESERVATIONS_EVENTS
        if r.date_debut.date() <= aujourdhui <= r.date_fin.date()
        and r.statut != StatutReservationEvenement.ANNULEE
    ]

def ajouter_option_a_reservation(
    reservation_id: str,
    option_id: str,
    quantite: int
) -> Optional[ReservationEvenement]:
    """Ajoute une option à une réservation d'événement"""
    options = _get_options_service()
    reservation = get_reservation_evenement(reservation_id)
    option = options['get'](option_id)
    
    if not reservation or not option:
        return None
    
    ligne = LigneOptionEvenement(
        option_id=option_id,
        quantite=quantite,
        prix_unitaire=option.prix_unitaire
    )
    
    reservation.options.append(ligne)
    
    # Recalculer le montant total
    salles = _get_salles_service()
    prix_salles = sum(salles['get'](sid).prix_location for sid in reservation.salles)
    reservation.calculer_montant(prix_salles)
    
    return reservation


# hotel_core/reservations/services/evenements_service.py
# Ajouter à la fin du fichier

def get_reservation_evenement_by_id(reservation_id: str) -> Optional[ReservationEvenement]:
    """Alias pour get_reservation_evenement"""
    return get_reservation_evenement(reservation_id)

def lister_toutes_reservations_evenements() -> List[ReservationEvenement]:
    """Liste toutes les réservations d'événements"""
    return _RESERVATIONS_EVENTS.copy()

def supprimer_reservation_evenement(reservation_id: str) -> bool:
    """Supprime définitivement une réservation d'événement"""
    global _RESERVATIONS_EVENTS
    initial_length = len(_RESERVATIONS_EVENTS)
    _RESERVATIONS_EVENTS = [r for r in _RESERVATIONS_EVENTS if r.id != reservation_id]
    return len(_RESERVATIONS_EVENTS) < initial_length

def evenements_a_venir() -> List[ReservationEvenement]:
    """Liste les événements à venir (date début > maintenant)"""
    maintenant = datetime.now()
    return [
        r for r in _RESERVATIONS_EVENTS
        if r.date_debut > maintenant
        and r.statut not in [StatutReservationEvenement.ANNULEE, StatutReservationEvenement.TERMINEE]
    ]

def evenements_en_cours() -> List[ReservationEvenement]:
    """Liste les événements en cours"""
    maintenant = datetime.now()
    return [
        r for r in _RESERVATIONS_EVENTS
        if r.date_debut <= maintenant <= r.date_fin
        and r.statut not in [StatutReservationEvenement.ANNULEE, StatutReservationEvenement.TERMINEE]
    ]

def evenements_passes() -> List[ReservationEvenement]:
    """Liste les événements passés"""
    maintenant = datetime.now()
    return [
        r for r in _RESERVATIONS_EVENTS
        if r.date_fin < maintenant
        and r.statut not in [StatutReservationEvenement.ANNULEE]
    ]
    
    