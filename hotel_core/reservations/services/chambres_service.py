# hotel_core/reservations/services/chambres_service.py
from typing import List, Optional
from datetime import date
from ..modele import ReservationChambre, StatutReservationChambre, TypeReservation

# Dépendances vers autres modules (injectées)
_chambres_service = None
_clients_service = None
_RESERVATIONS: List[ReservationChambre] = []

def _get_chambres_service():
    """Récupère le service chambres (injection lazy)"""
    global _chambres_service
    if _chambres_service is None:
        from hotel_core.chambres import get_chambre, changer_statut, StatutChambre, lister_chambres
        _chambres_service = {
            'get': get_chambre,
            'changer_statut': changer_statut,
            'StatutChambre': StatutChambre,
            'lister': lister_chambres
        }
    return _chambres_service

def _get_clients_service():
    """Récupère le service clients (injection lazy)"""
    global _clients_service
    if _clients_service is None:
        from hotel_core.clients import get_client
        _clients_service = {'get': get_client}
    return _clients_service

def ajouter_reservation_chambre(reservation: ReservationChambre) -> ReservationChambre:
    """Ajoute une réservation de chambre et bloque la chambre"""
    chambres = _get_chambres_service()
    clients = _get_clients_service()
    
    # Vérifier que la chambre existe
    chambre = chambres['get'](reservation.chambre_numero)
    if not chambre:
        raise ValueError(f"Chambre {reservation.chambre_numero} introuvable")
    
    # Vérifier que le client existe
    client = clients['get'](reservation.client_id)
    if not client:
        raise ValueError(f"Client {reservation.client_id} introuvable")
    
    # Vérifier que les dates sont valides
    if reservation.date_debut >= reservation.date_fin:
        raise ValueError("La date de début doit être avant la date de fin")
    
    if reservation.date_debut < date.today():
        raise ValueError("La date de début ne peut pas être dans le passé")
    
    # Vérifier disponibilité
    if not est_disponible_chambre(
        reservation.chambre_numero,
        reservation.date_debut,
        reservation.date_fin
    ):
        raise ValueError(f"Chambre {reservation.chambre_numero} non disponible sur cette période")
    
    # Bloquer la chambre
    chambres['changer_statut'](
        reservation.chambre_numero,
        chambres['StatutChambre'].RESERVEE
    )
    
    _RESERVATIONS.append(reservation)
    return reservation

def get_reservation_chambre(reservation_id: str) -> Optional[ReservationChambre]:
    """Récupère une réservation de chambre par son ID"""
    for reservation in _RESERVATIONS:
        if reservation.id == reservation_id:
            return reservation
    return None

def lister_reservations_chambres(
    statut: Optional[StatutReservationChambre] = None,
    chambre_numero: Optional[str] = None,
    client_id: Optional[str] = None
) -> List[ReservationChambre]:
    """Liste les réservations de chambres avec filtres"""
    resultats = _RESERVATIONS.copy()
    
    if statut:
        resultats = [r for r in resultats if r.statut == statut]
    if chambre_numero:
        resultats = [r for r in resultats if r.chambre_numero == chambre_numero]
    if client_id:
        resultats = [r for r in resultats if r.client_id == client_id]
    
    return resultats

def annuler_reservation_chambre(reservation_id: str) -> ReservationChambre:
    """Annule une réservation de chambre et libère la chambre"""
    chambres = _get_chambres_service()
    reservation = get_reservation_chambre(reservation_id)
    
    if not reservation:
        raise ValueError(f"Réservation {reservation_id} introuvable")
    
    if reservation.statut == StatutReservationChambre.ANNULEE:
        raise ValueError("Réservation déjà annulée")
    
    reservation.statut = StatutReservationChambre.ANNULEE
    
    # Libérer la chambre si elle est encore réservée
    chambre = chambres['get'](reservation.chambre_numero)
    if chambre and chambre.statut == chambres['StatutChambre'].RESERVEE:
        chambres['changer_statut'](
            reservation.chambre_numero,
            chambres['StatutChambre'].LIBRE
        )
    
    return reservation

def terminer_reservation_chambre(reservation_id: str) -> ReservationChambre:
    """Termine une réservation de chambre (checkout effectué)"""
    chambres = _get_chambres_service()
    reservation = get_reservation_chambre(reservation_id)
    
    if not reservation:
        raise ValueError(f"Réservation {reservation_id} introuvable")
    
    if reservation.statut == StatutReservationChambre.TERMINEE:
        raise ValueError("Réservation déjà terminée")
    
    reservation.statut = StatutReservationChambre.TERMINEE
    
    # Libérer la chambre pour nettoyage
    chambres['changer_statut'](
        reservation.chambre_numero,
        chambres['StatutChambre'].NETTOYAGE
    )
    
    return reservation

def est_disponible_chambre(
    chambre_numero: str,
    date_debut: date,
    date_fin: date
) -> bool:
    """Vérifie si une chambre est disponible sur une période"""
    chambres = _get_chambres_service()
    
    # Vérifier que la chambre existe
    try:
        chambre = chambres['get'](chambre_numero)
        if not chambre:
            return False
    except ValueError:
        return False
    
    # Si la chambre est occupée ou en nettoyage, pas disponible
    if chambre.statut in [
        chambres['StatutChambre'].OCCUPEE,
        chambres['StatutChambre'].NETTOYAGE
    ]:
        return False
    
    # Vérifier les réservations existantes
    for reservation in _RESERVATIONS:
        if reservation.chambre_numero != chambre_numero:
            continue
        
        if reservation.statut in [StatutReservationChambre.ANNULEE, StatutReservationChambre.TERMINEE]:
            continue
        
        # Vérifier chevauchement
        if not (date_fin <= reservation.date_debut or date_debut >= reservation.date_fin):
            return False
    
    return True

def chambres_disponibles(
    date_debut: date,
    date_fin: date
) -> List[str]:
    """Liste les numéros de chambres disponibles sur une période"""
    chambres = _get_chambres_service()
    disponibles = []
    
    toutes_chambres = chambres['lister']()
    
    for chambre in toutes_chambres:
        if est_disponible_chambre(chambre.numero, date_debut, date_fin):
            disponibles.append(chambre.numero)
    
    return disponibles

def reservations_chambres_actives() -> List[ReservationChambre]:
    """Liste les réservations de chambres actives (non terminées et non annulées)"""
    return [
        r for r in _RESERVATIONS
        if r.statut not in [StatutReservationChambre.TERMINEE, StatutReservationChambre.ANNULEE]
    ]

def reservations_chambres_du_jour(date_jour: date = None) -> List[ReservationChambre]:
    """Liste les réservations de chambres pour une date donnée"""
    if date_jour is None:
        date_jour = date.today()
    
    return [
        r for r in _RESERVATIONS
        if r.date_debut <= date_jour <= r.date_fin
        and r.statut not in [StatutReservationChambre.ANNULEE]
    ]
    
    
# hotel_core/reservations/services/chambres_service.py
# Ajouter à la fin du fichier

def get_reservation_chambre_by_id(reservation_id: str) -> Optional[ReservationChambre]:
    """Alias pour get_reservation_chambre"""
    return get_reservation_chambre(reservation_id)

def lister_toutes_reservations_chambres() -> List[ReservationChambre]:
    """Alias pour lister_reservations_chambres"""
    return lister_reservations_chambres()

def supprimer_reservation_chambre(reservation_id: str) -> bool:
    """Supprime définitivement une réservation de chambre"""
    global _RESERVATIONS
    initial_length = len(_RESERVATIONS)
    _RESERVATIONS = [r for r in _RESERVATIONS if r.id != reservation_id]
    return len(_RESERVATIONS) < initial_length
