# hotel_core/commande/__init__.py
"""
Module Commande - Cœur du système
Toutes les commandes (restaurant, bar, room service) passent par ici
"""

from .modele import (
    Commande,
    LigneCommande,
    SourceCommande,
    StatutCommandeGlobal,
    ModePaiement
)

from .service import (
    creer_commande,
    get_commande,
    get_commandes,
    get_commandes_by_source,
    get_commandes_by_client,
    get_commandes_en_cours,
    ajouter_ligne,
    supprimer_ligne,
    changer_statut,
    valider_commande,
    annuler_commande,
    terminer_commande,
    appliquer_remise,
    enregistrer_paiement,
    calculer_montant_total,
    commandes_par_source,
    chiffre_affaires_global
)

__all__ = [
    # Modèles
    "Commande",
    "LigneCommande",
    "SourceCommande",
    "StatutCommandeGlobal",
    "ModePaiement",
    
    # Services
    "creer_commande",
    "get_commande",
    "get_commandes",
    "get_commandes_by_source",
    "get_commandes_by_client",
    "get_commandes_en_cours",
    "ajouter_ligne",
    "supprimer_ligne",
    "changer_statut",
    "valider_commande",
    "annuler_commande",
    "terminer_commande",
    "appliquer_remise",
    "enregistrer_paiement",
    "calculer_montant_total",
    "commandes_par_source",
    "chiffre_affaires_global"
]

