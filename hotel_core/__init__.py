# hotel_core/__init__.py
"""
Hotel Core - Noyau métier pour ERP hôtelier
"""

__version__ = "1.0.0"

# ========== NOYAU CENTRAL ==========
from .noyau import MoteurHotel, CheckinResult, CheckoutResult
from .noyau import (
    HotelCoreError,
    ChambreIndisponibleError,
    ClientInexistantError,
    StockInsuffisantError
)

# ========== COMMANDE CENTRALE ==========
from .commande import (
    Commande, LigneCommande, SourceCommande, StatutCommandeGlobal, ModePaiement,
    creer_commande, get_commande, get_commandes, ajouter_ligne,
    changer_statut, valider_commande, annuler_commande
)

# ========== MENU (POS) ==========
from .menu import MenuItem, TypeMenu, CategorieMenu, get_menu_item, menu_items_actifs

# ========== PRODUCTION ==========
from .production import (
    Preparation, PosteCuisine, StatutPreparation,
    creer_preparations, commencer_preparation, terminer_preparation
)

# ========== STOCK ==========
from .stock.modele import (
    Produit, MouvementStock, Inventaire,
    Unite as StockUnite, TypeMouvement, StatutProduit, RaisonMouvement
)
from .stock.service import (
    ajouter_produit, get_produit, lister_produits,
    entree_stock, sortie_stock, ajuster_stock,
    get_valeur_stock, produits_en_rupture
)

# ========== RECETTES ==========
from .recettes.modele import (
    Recette, Ingredient, EtapePreparation,
    Unite as RecetteUnite, TypeRecette
)
from .recettes.service import (
    ajouter_recette, get_recette, lister_recettes,
    calculer_cout_revient, get_recette_by_nom
)

# ========== CHAMBRES ==========
from .chambres.modele import Chambre, StatutChambre
from .chambres.service import (
    ajouter_chambre, get_chambre, lister_chambres,
    changer_statut, supprimer_chambre
)

# ========== CLIENTS ==========
from .clients.modele import Client, TypeClient, StatutClient
from .clients.service import (
    ajouter_client, get_client, lister_clients,
    modifier_client, changer_statut_client
)

# ========== RÉSERVATIONS ==========
# ========== RÉSERVATIONS ==========
from .reservations.modele import (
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

# ========== RÉSERVATIONS ==========
from .reservations import (
    # Types
    TypeReservation,
    # Chambres
    StatutReservationChambre,
    ReservationChambre,
    # Événements
    TypeEvenement,
    StatutReservationEvenement,
    ReservationEvenement,
    SalleEvenement,
    OptionEvenement,
    LigneOptionEvenement,
    StatutSalle,
    # Services génériques
    get_reservation,
    lister_toutes_reservations,
    lister_reservations_par_type,
    supprimer_reservation,
    # Services chambres
    ajouter_reservation_chambre,
    get_reservation_chambre,
    lister_reservations_chambres,
    est_disponible_chambre,
    annuler_reservation_chambre,
    terminer_reservation_chambre,
    reservations_chambres_actives,
    reservations_chambres_du_jour,
    chambres_disponibles,
    # Services salles
    ajouter_salle,
    get_salle,
    lister_salles,
    modifier_salle,
    supprimer_salle,
    changer_statut_salle,
    # Services options
    ajouter_option,
    get_option,
    lister_options,
    modifier_option,
    supprimer_option,
    # Services événements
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
    # Stats
    statistiques_reservations
)

# ========== RESTAURANT ==========
from .restaurant.modele import Table, StatutTable, FileAttente
from .restaurant.service import (
    ajouter_table, get_table, lister_tables,
    tables_libres, tables_occupees,
    creer_commande_restaurant, get_commande_table,
    valider_commande_table, servir_table, liberer_table,
    ajouter_file_attente, get_file_attente, placer_client,
    statistiques_restaurant, occupation_tables, commandes_en_cours
)

# ========== BAR ==========
from .bar.modele import (
    TableBar, StatutTableBar, FileAttenteBar, TypeCommandeBar,
    StatutCommandeBar, LigneCommandeBar, CommandeBar,
    ProduitBar, TypeProduitBar, UniteProduitBar,
    SousUniteBar, LotBar, MouvementStockBar,
    TypeMouvementBar, RaisonMouvementBar
)
from .bar.services import (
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
    # Lots
    ajouter_lot, get_lots, retirer_quantite_lot,
    lots_perimes, lots_expiration_proche,
    # Stock
    entree_stock_bar, sortie_stock_bar, get_mouvements_produit,
    # Statistiques
    statistiques_bar, occupation_tables_bar
)

# ========== SALLES ==========
from .salles.modele import Salle, ReservationSalle, TypeSalle, StatutSalle
from .salles.service import (
    ajouter_salle, get_salle, lister_salles,
    reserver_salle, annuler_reservation_salle, salles_disponibles
)

# ========== FACTURATION ==========
from .facturation.modele import (
    Facture, LigneFacture, Paiement,
    TypeFacture, StatutFacture, ModePaiement as FactureModePaiement, TypeTVA
)
from .facturation.service import (
    creer_facture, get_facture, lister_factures,
    enregistrer_paiement, chiffre_affaires
)

# ========== IMMOBILISATIONS ==========
from .immobilisations.modele import (
    Immobilisation, TypeBien, MethodeAmortissement, StatutBien
)
from .immobilisations.service import (
    ajouter_immobilisation, get_immobilisation, lister_immobilisations,
    generer_ecritures_amortissement, valeur_totale_immobilisations
)

__all__ = [
    # Noyau
    "MoteurHotel", "CheckinResult", "CheckoutResult",
    "HotelCoreError", "ChambreIndisponibleError",
    "ClientInexistantError", "StockInsuffisantError",
    
    # Commande
    "Commande", "LigneCommande", "SourceCommande", "StatutCommandeGlobal", "ModePaiement",
    "creer_commande", "get_commande", "get_commandes", "ajouter_ligne",
    "changer_statut", "valider_commande", "annuler_commande",
    
    # Menu
    "MenuItem", "TypeMenu", "CategorieMenu", "get_menu_item", "menu_items_actifs",
    
    # Production
    "Preparation", "PosteCuisine", "StatutPreparation",
    "creer_preparations", "commencer_preparation", "terminer_preparation",
    
    # Stock
    "Produit", "MouvementStock", "Inventaire", "StockUnite", "TypeMouvement",
    "StatutProduit", "RaisonMouvement", "ajouter_produit", "get_produit",
    "lister_produits", "entree_stock", "sortie_stock", "ajuster_stock",
    "get_valeur_stock", "produits_en_rupture",
    
    # Recettes
    "Recette", "Ingredient", "EtapePreparation", "RecetteUnite", "TypeRecette",
    "ajouter_recette", "get_recette", "lister_recettes", "calculer_cout_revient",
    
    # Chambres
    "Chambre", "StatutChambre", "ajouter_chambre", "get_chambre",
    "lister_chambres", "changer_statut", "supprimer_chambre",
    
    # Clients
    "Client", "TypeClient", "StatutClient", "ajouter_client", "get_client",
    "lister_clients", "modifier_client", "changer_statut_client",
    
    # Réservations
    "Reservation", "StatutReservation", "ajouter_reservation", "get_reservation",
    "lister_reservations", "annuler_reservation", "terminer_reservation",
    "est_disponible",
    
    # Restaurant
    "Table", "StatutTable", "FileAttente", "ajouter_table", "get_table",
    "lister_tables", "tables_libres", "tables_occupees",
    "creer_commande_restaurant", "get_commande_table", "valider_commande_table",
    "servir_table", "liberer_table", "ajouter_file_attente", "get_file_attente",
    "placer_client", "statistiques_restaurant", "occupation_tables", "commandes_en_cours",
    
    # Bar
    "TableBar", "StatutTableBar", "FileAttenteBar", "TypeCommandeBar",
    "StatutCommandeBar", "LigneCommandeBar", "CommandeBar",
    "ProduitBar", "TypeProduitBar", "UniteProduitBar",
    "SousUniteBar", "LotBar", "MouvementStockBar", "TypeMouvementBar", "RaisonMouvementBar",
    "ajouter_table_bar", "get_table_bar", "lister_tables_bar",
    "tables_libres_bar", "tables_occupees_bar", "changer_statut_table_bar",
    "assigner_serveur_bar", "liberer_table_bar",
    "creer_commande_bar", "ajouter_ligne_commande_bar",
    "get_commande_table_bar", "valider_commande_table_bar", "servir_table_bar",
    "get_commande_bar", "lister_commandes_bar", "changer_statut_commande_bar",
    "annuler_commande_bar", "commandes_en_cours",
    "ajouter_file_attente_bar", "get_file_attente_bar", "placer_client_bar",
    "ajouter_produit_bar", "get_produit_bar", "get_produit_bar_by_code",
    "lister_produits_bar", "modifier_produit_bar", "supprimer_produit_bar",
    "produits_en_alerte_bar", "produits_en_rupture_bar",
    "ajouter_lot", "get_lots", "retirer_quantite_lot",
    "lots_perimes", "lots_expiration_proche",
    "entree_stock_bar", "sortie_stock_bar", "get_mouvements_produit",
    "statistiques_bar", "occupation_tables_bar",
    
    # Salles
    "Salle", "ReservationSalle", "TypeSalle", "StatutSalle",
    "ajouter_salle", "get_salle", "lister_salles", "reserver_salle",
    "annuler_reservation_salle", "salles_disponibles",
    
    # Facturation
    "Facture", "LigneFacture", "Paiement", "TypeFacture", "StatutFacture",
    "FactureModePaiement", "TypeTVA", "creer_facture", "get_facture",
    "lister_factures", "enregistrer_paiement", "chiffre_affaires",
    
    # Immobilisations
    "Immobilisation", "TypeBien", "MethodeAmortissement", "StatutBien",
    "ajouter_immobilisation", "get_immobilisation", "lister_immobilisations",
    "generer_ecritures_amortissement", "valeur_totale_immobilisations"
]

