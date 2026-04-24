from .modele import Client, TypeClient, StatutClient
from .service import (
    ajouter_client,
    get_client,
    get_client_by_telephone,
    lister_clients,
    modifier_client,
    changer_statut_client,
    supprimer_client,
    nombre_clients_actifs,
    rechercher_clients
)

__all__ = [
    "Client",
    "TypeClient", 
    "StatutClient",
    "ajouter_client",
    "get_client",
    "get_client_by_telephone",
    "lister_clients",
    "modifier_client",
    "changer_statut_client",
    "supprimer_client",
    "nombre_clients_actifs",
    "rechercher_clients"
]

