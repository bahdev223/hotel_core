# hotel_core/bar/__init__.py
from .modele import (
    TableBar, StatutTableBar, FileAttenteBar, TypeCommandeBar,
    StatutCommandeBar, LigneCommandeBar, CommandeBar,
    ProduitBar, TypeProduitBar, UniteProduitBar,
    SousUniteBar, LotBar, MouvementStockBar,
    TypeMouvementBar, RaisonMouvementBar
)
from .services import (
    # Tables
    ajouter_table_bar, get_table_bar, lister_tables_bar,
    tables_libres_bar, tables_occupees_bar, changer_statut_table_bar,
    assigner_serveur_bar, liberer_table_bar,
    # Commandes
    creer_commande_bar, ajouter_ligne_commande_bar,
    get_commande_table_bar, valider_commande_table_bar, servir_table_bar,
    get_commande_bar, lister_commandes_bar,
    changer_statut_commande_bar, annuler_commande_bar, commandes_en_cours,
    # File attente
    ajouter_file_attente_bar, get_file_attente_bar, placer_client_bar,
    # Produits
    ajouter_produit_bar, get_produit_bar, get_produit_bar_by_code,
    lister_produits_bar, modifier_produit_bar, supprimer_produit_bar,
    produits_en_alerte_bar, produits_en_rupture_bar,
    # Sous-unités
    ajouter_sous_unite, get_sous_unites, supprimer_sous_unite,
    # Lots
    ajouter_lot, get_lots, get_lot, retirer_quantite_lot,
    lots_perimes, lots_expiration_proche, get_lots_by_produit,
    # Stock
    entree_stock_bar, sortie_stock_bar, get_mouvements_produit,
    get_mouvements_recents,
    # Statistiques
    statistiques_bar, occupation_tables_bar
)

__all__ = [
    # Modèles
    "TableBar", "StatutTableBar", "FileAttenteBar", "TypeCommandeBar",
    "StatutCommandeBar", "LigneCommandeBar", "CommandeBar",
    "ProduitBar", "TypeProduitBar", "UniteProduitBar",
    "SousUniteBar", "LotBar", "MouvementStockBar",
    "TypeMouvementBar", "RaisonMouvementBar",
    # Services tables
    "ajouter_table_bar", "get_table_bar", "lister_tables_bar",
    "tables_libres_bar", "tables_occupees_bar", "changer_statut_table_bar",
    "assigner_serveur_bar", "liberer_table_bar",
    # Services commandes
    "creer_commande_bar", "ajouter_ligne_commande_bar",
    "get_commande_table_bar", "valider_commande_table_bar", "servir_table_bar",
    "get_commande_bar", "lister_commandes_bar",
    "changer_statut_commande_bar", "annuler_commande_bar", "commandes_en_cours",
    # Services file attente
    "ajouter_file_attente_bar", "get_file_attente_bar", "placer_client_bar",
    # Services produits
    "ajouter_produit_bar", "get_produit_bar", "get_produit_bar_by_code",
    "lister_produits_bar", "modifier_produit_bar", "supprimer_produit_bar",
    "produits_en_alerte_bar", "produits_en_rupture_bar",
    # Services sous-unités
    "ajouter_sous_unite", "get_sous_unites", "supprimer_sous_unite",
    # Services lots
    "ajouter_lot", "get_lots", "get_lot", "retirer_quantite_lot",
    "lots_perimes", "lots_expiration_proche", "get_lots_by_produit",
    # Services stock
    "entree_stock_bar", "sortie_stock_bar", "get_mouvements_produit",
    "get_mouvements_recents",
    # Services statistiques
    "statistiques_bar", "occupation_tables_bar"
]

