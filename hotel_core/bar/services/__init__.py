# hotel_core/bar/services/__init__.py
from .table_service import (
    ajouter_table_bar, get_table_bar, lister_tables_bar,
    tables_libres_bar, tables_occupees_bar, changer_statut_table_bar,
    assigner_serveur_bar, liberer_table_bar
)
from .commande_service import (
    creer_commande_bar, ajouter_ligne_commande_bar,
    get_commande_table_bar, valider_commande_table_bar, servir_table_bar,
    get_commande_bar, lister_commandes_bar,
    changer_statut_commande_bar, annuler_commande_bar, commandes_en_cours
)
from .file_attente_service import (
    ajouter_file_attente_bar, get_file_attente_bar, placer_client_bar,
    get_file_attente_count, retirer_client_file
)
from .produit_service import (
    ajouter_produit_bar, get_produit_bar, get_produit_bar_by_code,
    lister_produits_bar, modifier_produit_bar, supprimer_produit_bar,
    produits_en_alerte_bar, produits_en_rupture_bar
)
from .sous_unite_service import (
    ajouter_sous_unite, get_sous_unites, get_sous_unite,
    modifier_sous_unite, supprimer_sous_unite, get_prix_sous_unite
)
from .lot_service import (
    ajouter_lot, get_lots, get_lot, retirer_quantite_lot,
    lots_perimes, lots_expiration_proche, get_lots_by_produit
)
from .stock_service import (
    entree_stock_bar, sortie_stock_bar, get_mouvements_produit,
    get_mouvements_recents
)
from .statistique_service import (
    statistiques_bar, occupation_tables_bar, stock_stats,
    top_produits_plus_vendus, chiffre_affaires_par_mois
)

__all__ = [
    # Tables
    "ajouter_table_bar", "get_table_bar", "lister_tables_bar",
    "tables_libres_bar", "tables_occupees_bar", "changer_statut_table_bar",
    "assigner_serveur_bar", "liberer_table_bar",
    # Commandes
    "creer_commande_bar", "ajouter_ligne_commande_bar",
    "get_commande_table_bar", "valider_commande_table_bar", "servir_table_bar",
    "get_commande_bar", "lister_commandes_bar",
    "changer_statut_commande_bar", "annuler_commande_bar", "commandes_en_cours",
    # File attente
    "ajouter_file_attente_bar", "get_file_attente_bar", "placer_client_bar",
    "get_file_attente_count", "retirer_client_file",
    # Produits
    "ajouter_produit_bar", "get_produit_bar", "get_produit_bar_by_code",
    "lister_produits_bar", "modifier_produit_bar", "supprimer_produit_bar",
    "produits_en_alerte_bar", "produits_en_rupture_bar",
    # Sous-unités
    "ajouter_sous_unite", "get_sous_unites", "get_sous_unite",
    "modifier_sous_unite", "supprimer_sous_unite", "get_prix_sous_unite",
    # Lots
    "ajouter_lot", "get_lots", "get_lot", "retirer_quantite_lot",
    "lots_perimes", "lots_expiration_proche", "get_lots_by_produit",
    # Stock
    "entree_stock_bar", "sortie_stock_bar", "get_mouvements_produit",
    "get_mouvements_recents",
    # Statistiques
    "statistiques_bar", "occupation_tables_bar", "stock_stats",
    "top_produits_plus_vendus", "chiffre_affaires_par_mois"
]

