# hotel_core/facturation/__init__.py
from .modele import (
    Facture, LigneFacture, Paiement,
    TypeFacture, StatutFacture, ModePaiement, TypeTVA
)
from .service import (
    creer_facture, get_facture, get_facture_by_numero,
    lister_factures, enregistrer_paiement, annuler_facture,
    generer_numero_facture, statistiques_facturation
)

__all__ = [
    "Facture", "LigneFacture", "Paiement",
    "TypeFacture", "StatutFacture", "ModePaiement", "TypeTVA",
    "creer_facture", "get_facture", "get_facture_by_numero",
    "lister_factures", "enregistrer_paiement", "annuler_facture",
    "generer_numero_facture", "statistiques_facturation"
]
