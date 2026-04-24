# hotel_core/reservations/services/stats_service.py
from .chambres_service import (
    lister_reservations_chambres, 
    StatutReservationChambre
)
from .evenements_service import (
    lister_reservations_evenements,
    StatutReservationEvenement
)

def statistiques_reservations() -> dict:
    """Statistiques globales des réservations"""
    chambres = lister_reservations_chambres()
    evenements = lister_reservations_evenements()
    
    # Statistiques chambres
    chambres_confirmees = len([r for r in chambres if r.statut == StatutReservationChambre.CONFIRMEE])
    chambres_annulees = len([r for r in chambres if r.statut == StatutReservationChambre.ANNULEE])
    chambres_terminees = len([r for r in chambres if r.statut == StatutReservationChambre.TERMINEE])
    
    # Statistiques événements
    events_confirmees = len([r for r in evenements if r.statut == StatutReservationEvenement.CONFIRMEE])
    events_attente = len([r for r in evenements if r.statut == StatutReservationEvenement.EN_ATTENTE])
    events_annulees = len([r for r in evenements if r.statut == StatutReservationEvenement.ANNULEE])
    events_terminees = len([r for r in evenements if r.statut == StatutReservationEvenement.TERMINEE])
    
    # Calcul du chiffre d'affaires
    ca_chambres = sum((r.montant_total or 0) for r in chambres if r.statut != StatutReservationChambre.ANNULEE)
    ca_evenements = sum(float(r.montant_total or 0) for r in evenements if r.statut != StatutReservationEvenement.ANNULEE)
    
    return {
        'total_chambres': len(chambres),
        'total_evenements': len(evenements),
        'total': len(chambres) + len(evenements),
        'chambres': {
            'confirmees': chambres_confirmees,
            'annulees': chambres_annulees,
            'terminees': chambres_terminees,
            'ca': ca_chambres
        },
        'evenements': {
            'en_attente': events_attente,
            'confirmees': events_confirmees,
            'annulees': events_annulees,
            'terminees': events_terminees,
            'ca': ca_evenements
        },
        'ca_total': ca_chambres + ca_evenements
    }
    
    
    