# hotel_core/bar/services/statistique_service.py
"""
Service pour les statistiques du bar
"""

from typing import List, Dict
from datetime import datetime, date
from decimal import Decimal

from .table_service import tables_libres_bar, tables_occupees_bar
from .file_attente_service import get_file_attente_count
from .produit_service import lister_produits_bar, produits_en_alerte_bar, produits_en_rupture_bar


def statistiques_bar(date_stats: datetime = None) -> dict:
    """Statistiques du bar"""
    from hotel_core.commande import get_commandes, SourceCommande, StatutCommandeGlobal
    
    if date_stats is None:
        date_stats = datetime.now()
    
    commandes = get_commandes(source=SourceCommande.BAR)
    commandes_jour = [c for c in commandes if c.date_commande.date() == date_stats.date()]
    
    total_commandes = len(commandes_jour)
    total_ca = sum(c.montant_final for c in commandes_jour if c.statut == StatutCommandeGlobal.FACTUREE)
    
    return {
        "date": date_stats.date(),
        "tables_occupees": len(tables_occupees_bar()),
        "tables_libres": len(tables_libres_bar()),
        "total_commandes": total_commandes,
        "chiffre_affaires": total_ca,
        "file_attente": get_file_attente_count()
    }


def occupation_tables_bar() -> dict:
    """Taux d'occupation des tables"""
    from .table_service import lister_tables_bar
    
    tables = lister_tables_bar()
    total = len(tables)
    if total == 0:
        return {"taux": 0, "occupees": 0, "libres": 0}
    
    occupees = len([t for t in tables if t.statut.value == "OCCUPEE"])
    
    return {
        "taux": round(occupees / total * 100, 1),
        "occupees": occupees,
        "libres": len([t for t in tables if t.statut.value == "LIBRE"]),
        "total": total
    }


def stock_stats() -> dict:
    """Statistiques de stock"""
    produits = lister_produits_bar(actif=True)
    
    valeur_totale = sum(float(p.prix) * float(p.quantite_stock) for p in produits)
    produits_alerte = len(produits_en_alerte_bar())
    produits_rupture = len(produits_en_rupture_bar())
    
    return {
        "total_produits": len(produits),
        "valeur_stock": valeur_totale,
        "produits_alerte": produits_alerte,
        "produits_rupture": produits_rupture
    }


def top_produits_plus_vendus(limit: int = 10) -> List[Dict]:
    """Top des produits les plus vendus"""
    from hotel_core.commande import get_commandes, SourceCommande
    
    commandes = get_commandes(source=SourceCommande.BAR)
    ventes = {}
    
    for commande in commandes:
        for ligne in commande.lignes:
            produit_id = ligne.menu_item_id
            if produit_id not in ventes:
                ventes[produit_id] = {"quantite": 0, "montant": 0}
            ventes[produit_id]["quantite"] += ligne.quantite
            ventes[produit_id]["montant"] += ligne.montant
    
    # Trier par quantité
    top = sorted(ventes.items(), key=lambda x: x[1]["quantite"], reverse=True)[:limit]
    
    resultats = []
    for produit_id, data in top:
        from .produit_service import get_produit_bar
        produit = get_produit_bar(produit_id)
        resultats.append({
            "id": produit_id,
            "nom": produit.nom if produit else produit_id,
            "quantite": data["quantite"],
            "montant": data["montant"]
        })
    
    return resultats


def chiffre_affaires_par_mois(annee: int = None) -> Dict[int, float]:
    """Chiffre d'affaires par mois"""
    from hotel_core.commande import get_commandes, SourceCommande, StatutCommandeGlobal
    
    if annee is None:
        annee = datetime.now().year
    
    commandes = get_commandes(source=SourceCommande.BAR)
    
    ca_par_mois = {i: 0.0 for i in range(1, 13)}
    
    for commande in commandes:
        if commande.date_commande.year == annee and commande.statut == StatutCommandeGlobal.FACTUREE:
            mois = commande.date_commande.month
            ca_par_mois[mois] += float(commande.montant_final)
    
    return ca_par_mois


