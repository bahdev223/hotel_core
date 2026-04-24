# hotel_core/restaurant/__init__.py
"""
Module Restaurant - Gestion complète (tables, commandes, stock, recettes)
Version standalone - Peut être vendu séparément
"""

from .modele import *
from .service import *

__version__ = "1.0.0"
from .modele import *
from .service import *

from .service import (
    ajouter_table,
    get_table,
    lister_tables,
    tables_libres,
    tables_occupees,
    changer_statut_table,
    assigner_serveur,
    creer_commande_restaurant,
    ajouter_ligne_commande,
    get_commande_table,
    valider_commande_table,
    servir_table,
    liberer_table,
    ajouter_file_attente,
    get_file_attente,
    placer_client,
    statistiques_restaurant,
    occupation_tables, commandes_en_cours, 
)

__all__ = [
    "Table",
    "StatutTable",
    "FileAttente",
    "ajouter_table",
    "get_table",
    "lister_tables",
    "tables_libres",
    "tables_occupees",
    "changer_statut_table",
    "assigner_serveur",
    "creer_commande_restaurant",
    "ajouter_ligne_commande",
    "get_commande_table",
    "valider_commande_table",
    "servir_table",
    "liberer_table",
    "ajouter_file_attente",
    "get_file_attente",
    "placer_client",
    "statistiques_restaurant",
    "occupation_tables"
]
