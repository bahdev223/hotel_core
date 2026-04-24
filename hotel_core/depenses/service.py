# hotel_core/depenses/service.py
"""
Service de gestion des dépenses
"""

from typing import List, Optional, Dict
from datetime import date, datetime, timedelta
from .modele import Depense, Budget, CategorieDepense, StatutDepense, ModePaiementDepense

_DEPENSES: Dict[str, Depense] = {}
_BUDGETS: Dict[str, Budget] = {}
_compteur_depenses = 0


def _generer_reference() -> str:
    global _compteur_depenses
    _compteur_depenses += 1
    return f"DEP-{datetime.now().strftime('%Y%m')}-{_compteur_depenses:04d}"


def ajouter_depense(
    categorie: CategorieDepense,
    montant: float,
    description: str,
    date_depense: date = None,
    fournisseur: str = None,
    facture_ref: str = None,
    mode_paiement: ModePaiementDepense = ModePaiementDepense.ESPECES,
    beneficiaire: str = None,
    notes: str = None,
    created_by: str = None
) -> Depense:
    """Ajoute une nouvelle dépense"""
    if date_depense is None:
        date_depense = date.today()
    
    depense = Depense(
        id=_generer_reference(),
        reference=_generer_reference(),
        date_depense=date_depense,
        categorie=categorie,
        montant=montant,
        description=description,
        fournisseur=fournisseur,
        facture_ref=facture_ref,
        mode_paiement=mode_paiement,
        beneficiaire=beneficiaire,
        notes=notes,
        created_by=created_by
    )
    
    _DEPENSES[depense.id] = depense
    return depense


def get_depense(depense_id: str) -> Optional[Depense]:
    return _DEPENSES.get(depense_id)


def get_depenses(
    categorie: CategorieDepense = None,
    date_debut: date = None,
    date_fin: date = None,
    statut: StatutDepense = None,
    fournisseur: str = None
) -> List[Depense]:
    """Liste les dépenses avec filtres"""
    resultats = list(_DEPENSES.values())
    
    if categorie:
        resultats = [d for d in resultats if d.categorie == categorie]
    if date_debut:
        resultats = [d for d in resultats if d.date_depense >= date_debut]
    if date_fin:
        resultats = [d for d in resultats if d.date_depense <= date_fin]
    if statut:
        resultats = [d for d in resultats if d.statut == statut]
    if fournisseur:
        resultats = [d for d in resultats if d.fournisseur and fournisseur.lower() in d.fournisseur.lower()]
    
    return sorted(resultats, key=lambda x: x.date_depense, reverse=True)


def get_depenses_par_mois(annee: int, mois: int) -> List[Depense]:
    """Liste les dépenses d'un mois spécifique"""
    return [
        d for d in _DEPENSES.values()
        if d.date_depense.year == annee and d.date_depense.month == mois
    ]


def get_depenses_par_categorie(annee: int, mois: int = None) -> Dict[str, float]:
    """Total des dépenses par catégorie"""
    resultats = {c.value: 0.0 for c in CategorieDepense}
    
    for depense in _DEPENSES.values():
        if depense.date_depense.year == annee:
            if mois is None or depense.date_depense.month == mois:
                resultats[depense.categorie.value] += depense.montant
    
    return {k: v for k, v in resultats.items() if v > 0}


def valider_depense(depense_id: str, valideur: str) -> Depense:
    """Valide une dépense"""
    depense = get_depense(depense_id)
    if not depense:
        raise ValueError(f"Dépense {depense_id} introuvable")
    
    depense.statut = StatutDepense.VALIDEE
    return depense


def payer_depense(depense_id: str, mode_paiement: ModePaiementDepense, caissier: str) -> Depense:
    """Marque une dépense comme payée"""
    depense = get_depense(depense_id)
    if not depense:
        raise ValueError(f"Dépense {depense_id} introuvable")
    
    depense.statut = StatutDepense.PAYEE
    depense.mode_paiement = mode_paiement
    depense.date_paiement = datetime.now()
    return depense


def annuler_depense(depense_id: str, raison: str = None) -> Depense:
    """Annule une dépense"""
    depense = get_depense(depense_id)
    if not depense:
        raise ValueError(f"Dépense {depense_id} introuvable")
    
    depense.statut = StatutDepense.ANNULEE
    if raison:
        depense.notes = f"{depense.notes or ''}\nAnnulée: {raison}"
    return depense


def total_depenses_mois(annee: int, mois: int) -> float:
    """Total des dépenses pour un mois"""
    depenses = get_depenses_par_mois(annee, mois)
    return sum(d.montant for d in depenses if d.statut != StatutDepense.ANNULEE)


def total_depenses_annee(annee: int) -> float:
    """Total des dépenses pour une année"""
    total = 0
    for depense in _DEPENSES.values():
        if depense.date_depense.year == annee and depense.statut != StatutDepense.ANNULEE:
            total += depense.montant
    return total


# ========== BUDGET ==========

def definir_budget(
    categorie: CategorieDepense,
    annee: int,
    mois: int,
    montant_prevu: float,
    notes: str = None
) -> Budget:
    """Définit un budget par catégorie"""
    budget_id = f"BUD-{annee}{mois:02d}-{categorie.value}"
    
    budget = Budget(
        id=budget_id,
        categorie=categorie,
        annee=annee,
        mois=mois,
        montant_prevu=montant_prevu,
        notes=notes
    )
    
    _BUDGETS[budget_id] = budget
    return budget


def get_budget(categorie: CategorieDepense, annee: int, mois: int) -> Optional[Budget]:
    """Récupère le budget d'une catégorie"""
    budget_id = f"BUD-{annee}{mois:02d}-{categorie.value}"
    return _BUDGETS.get(budget_id)


def mettre_a_jour_budget_reel(budget_id: str, montant_reel: float) -> Budget:
    """Met à jour le montant réel d'un budget"""
    budget = _BUDGETS.get(budget_id)
    if not budget:
        raise ValueError(f"Budget {budget_id} introuvable")
    
    budget.montant_reel = montant_reel
    return budget


def rapports_depenses(annee: int, mois: int = None) -> dict:
    """Génère un rapport des dépenses"""
    if mois:
        depenses = get_depenses_par_mois(annee, mois)
        total = total_depenses_mois(annee, mois)
        par_categorie = get_depenses_par_categorie(annee, mois)
        periode = f"{mois:02d}/{annee}"
    else:
        depenses = [d for d in _DEPENSES.values() if d.date_depense.year == annee]
        total = total_depenses_annee(annee)
        par_categorie = get_depenses_par_categorie(annee)
        periode = str(annee)
    
    return {
        "periode": periode,
        "total_depenses": total,
        "nb_depenses": len(depenses),
        "par_categorie": par_categorie,
        "top_fournisseurs": _top_fournisseurs(depenses),
        "details": depenses[:20]
    }


def _top_fournisseurs(depenses: List[Depense]) -> List[dict]:
    """Top fournisseurs"""
    fournisseurs = {}
    for d in depenses:
        if d.fournisseur:
            fournisseurs[d.fournisseur] = fournisseurs.get(d.fournisseur, 0) + d.montant
    
    return sorted(
        [{"nom": k, "montant": v} for k, v in fournisseurs.items()],
        key=lambda x: x["montant"],
        reverse=True
    )[:5]
    
    
    