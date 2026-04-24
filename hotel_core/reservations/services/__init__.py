# hotel_core/reservations/services/__init__.py
from .chambres_service import (
    ajouter_reservation_chambre,
    get_reservation_chambre,
    lister_reservations_chambres,
    annuler_reservation_chambre,
    terminer_reservation_chambre,
    est_disponible_chambre,
    chambres_disponibles,
    reservations_chambres_actives,
    reservations_chambres_du_jour,
    supprimer_reservation_chambre,
    lister_toutes_reservations_chambres,
    get_reservation_chambre_by_id
)

from .evenements_service import (
    reserver_evenement,
    get_reservation_evenement,
    lister_reservations_evenements,
    salle_disponible,
    salles_disponibles,
    annuler_reservation_evenement,
    confirmer_reservation_evenement,
    terminer_reservation_evenement,
    evenements_aujourdhui,
    ajouter_option_a_reservation,
    supprimer_reservation_evenement,
    lister_toutes_reservations_evenements,
    get_reservation_evenement_by_id,
    evenements_a_venir,
    evenements_en_cours,
    evenements_passes
)

from .salles_service import (
    ajouter_salle,
    get_salle,
    lister_salles,
    modifier_salle,
    supprimer_salle,
    changer_statut_salle
)

from .options_service import (
    ajouter_option,
    get_option,
    lister_options,
    modifier_option,
    supprimer_option
)

from .stats_service import statistiques_reservations

from .generique_service import (
    get_reservation,
    lister_toutes_reservations,
    lister_reservations_par_type,
    supprimer_reservation,
    compter_reservations
)

__all__ = [
    # Chambres
    "ajouter_reservation_chambre",
    "get_reservation_chambre",
    "lister_reservations_chambres",
    "annuler_reservation_chambre",
    "terminer_reservation_chambre",
    "est_disponible_chambre",
    "chambres_disponibles",
    "reservations_chambres_actives",
    "reservations_chambres_du_jour",
    "supprimer_reservation_chambre",
    "lister_toutes_reservations_chambres",
    "get_reservation_chambre_by_id",
    
    # Événements
    "reserver_evenement",
    "get_reservation_evenement",
    "lister_reservations_evenements",
    "salle_disponible",
    "salles_disponibles",
    "annuler_reservation_evenement",
    "confirmer_reservation_evenement",
    "terminer_reservation_evenement",
    "evenements_aujourdhui",
    "ajouter_option_a_reservation",
    "supprimer_reservation_evenement",
    "lister_toutes_reservations_evenements",
    "get_reservation_evenement_by_id",
    "evenements_a_venir",
    "evenements_en_cours",
    "evenements_passes",
    
    # Salles
    "ajouter_salle",
    "get_salle",
    "lister_salles",
    "modifier_salle",
    "supprimer_salle",
    "changer_statut_salle",
    
    # Options
    "ajouter_option",
    "get_option",
    "lister_options",
    "modifier_option",
    "supprimer_option",
    
    # Stats
    "statistiques_reservations",
    
    # Générique
    "get_reservation",
    "lister_toutes_reservations",
    "lister_reservations_par_type",
    "supprimer_reservation",
    "compter_reservations"
]

