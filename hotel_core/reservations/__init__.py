# hotel_core/reservations/__init__.py
"""
Module de réservations - Gère les réservations de chambres et d'événements
"""

from .modele import (
    TypeReservation,
    StatutReservationChambre,
    ReservationChambre,
    TypeEvenement,
    StatutReservationEvenement,
    ReservationEvenement,
    SalleEvenement,
    OptionEvenement,
    LigneOptionEvenement,
    StatutSalle
)

from .services.chambres_service import (
    ajouter_reservation_chambre,
    get_reservation_chambre,
    lister_reservations_chambres,
    annuler_reservation_chambre,
    terminer_reservation_chambre,
    est_disponible_chambre,
    chambres_disponibles,
    reservations_chambres_actives,
    reservations_chambres_du_jour,
)

from .services.evenements_service import (
    reserver_evenement,
    get_reservation_evenement,
    lister_reservations_evenements,
    salle_disponible,
    salles_disponibles,
    annuler_reservation_evenement,
    confirmer_reservation_evenement,
    terminer_reservation_evenement,
    evenements_aujourdhui,
    evenements_a_venir,
    ajouter_option_a_reservation,
)

from .services.salles_service import (
    ajouter_salle,
    get_salle,
    lister_salles,
    modifier_salle,
    supprimer_salle,
    changer_statut_salle,
)

from .services.options_service import (
    ajouter_option,
    get_option,
    lister_options,
    modifier_option,
    supprimer_option,
)

from .services.stats_service import statistiques_reservations

from .services.generique_service import (
    get_reservation,
    lister_toutes_reservations,
    lister_reservations_par_type,
    supprimer_reservation,
)

__version__ = "1.0.0"

__all__ = [
    # Types
    "TypeReservation",
    "StatutReservationChambre",
    "ReservationChambre",
    "TypeEvenement",
    "StatutReservationEvenement",
    "ReservationEvenement",
    "SalleEvenement",
    "OptionEvenement",
    "LigneOptionEvenement",
    "StatutSalle",
    # Services génériques
    "get_reservation",
    "lister_toutes_reservations",
    "lister_reservations_par_type",
    "supprimer_reservation",
    # Services chambres
    "ajouter_reservation_chambre",
    "get_reservation_chambre",
    "lister_reservations_chambres",
    "annuler_reservation_chambre",
    "terminer_reservation_chambre",
    "est_disponible_chambre",
    "chambres_disponibles",
    "reservations_chambres_actives",
    "reservations_chambres_du_jour",
    # Services événements
    "reserver_evenement",
    "get_reservation_evenement",
    "lister_reservations_evenements",
    "salle_disponible",
    "salles_disponibles",
    "annuler_reservation_evenement",
    "confirmer_reservation_evenement",
    "terminer_reservation_evenement",
    "evenements_aujourdhui",
    "evenements_a_venir",
    "ajouter_option_a_reservation",
    # Services salles
    "ajouter_salle",
    "get_salle",
    "lister_salles",
    "modifier_salle",
    "supprimer_salle",
    "changer_statut_salle",
    # Services options
    "ajouter_option",
    "get_option",
    "lister_options",
    "modifier_option",
    "supprimer_option",
    # Stats
    "statistiques_reservations",
]

