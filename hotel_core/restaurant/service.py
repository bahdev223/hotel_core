# hotel_core/restaurant/service.py
"""
Service Restaurant - Gestion complète (tables, commandes, stock, recettes)
Version avec dossier modele/ séparé
"""

from typing import List, Optional, Dict
from datetime import datetime
import uuid

from .modele import (
    # Enums
    StatutTable, StatutCommande, TypeCommande,
    CategorieProduit, UniteProduit,
    TypeMouvementStock, RaisonMouvementStock,
    TypeRecette, UniteIngredient,
    # Modèles
    Table, FileAttente, LigneCommande, CommandeRestaurant,
    ProduitRestaurant, MouvementStockRestaurant,
    Ingredient, EtapePreparation, Recette
)


# ========== STOCKAGE EN MÉMOIRE ==========
_TABLES: Dict[str, Table] = {}
_FILES_ATTENTE: Dict[str, FileAttente] = {}
_COMMANDES: Dict[str, CommandeRestaurant] = {}
_PRODUITS: Dict[str, ProduitRestaurant] = {}
_MOUVEMENTS: List[MouvementStockRestaurant] = []
_RECETTES: Dict[str, Recette] = {}

_compteur_file = 0
_compteur_mouvement = 0


# ========== FONCTIONS UTILITAIRES ==========

def _generer_id_file() -> str:
    global _compteur_file
    _compteur_file += 1
    return f"FILE-{_compteur_file:04d}"

def _generer_id_mouvement() -> str:
    global _compteur_mouvement
    _compteur_mouvement += 1
    return f"MOV-{_compteur_mouvement:04d}"


# ========== GESTION DES TABLES ==========

def ajouter_table(numero: str, capacite: int, zone: str = None) -> Table:
    """Ajoute une nouvelle table"""
    if numero in _TABLES:
        raise ValueError(f"Table {numero} existe déjà")
    
    table = Table(numero=numero, capacite=capacite, zone=zone)
    _TABLES[numero] = table
    return table


def get_table(numero: str) -> Optional[Table]:
    """Récupère une table"""
    return _TABLES.get(numero)


def lister_tables(
    statut: Optional[StatutTable] = None,
    zone: Optional[str] = None
) -> List[Table]:
    """Liste les tables avec filtres"""
    tables = list(_TABLES.values())
    
    if statut:
        tables = [t for t in tables if t.statut == statut]
    if zone:
        tables = [t for t in tables if t.zone == zone]
    
    return sorted(tables, key=lambda x: x.numero)


def tables_libres() -> List[Table]:
    """Liste les tables libres"""
    return [t for t in _TABLES.values() if t.statut == StatutTable.LIBRE]


def tables_occupees() -> List[Table]:
    """Liste les tables occupées"""
    return [t for t in _TABLES.values() if t.statut == StatutTable.OCCUPEE]


def changer_statut_table(numero: str, nouveau_statut: StatutTable) -> Table:
    """Change le statut d'une table"""
    table = get_table(numero)
    if not table:
        raise ValueError(f"Table {numero} introuvable")
    
    table.statut = nouveau_statut
    return table


def assigner_serveur(table_numero: str, serveur_id: str) -> Table:
    """Assigne un serveur à une table"""
    table = get_table(table_numero)
    if not table:
        raise ValueError(f"Table {table_numero} introuvable")
    
    table.serveur_id = serveur_id
    return table


def liberer_table(table_numero: str) -> Table:
    """Libère une table (fin de service)"""
    table = get_table(table_numero)
    if not table:
        raise ValueError(f"Table {table_numero} introuvable")
    
    table.statut = StatutTable.LIBRE
    table.commande_id = None
    table.serveur_id = None
    table.heure_arrivee = None
    table.nombre_couverts = 0
    
    return table


# ========== FILE D'ATTENTE ==========

def ajouter_file_attente(nombre_personnes: int, nom_client: str = None, telephone: str = None) -> FileAttente:
    """Ajoute un client dans la file d'attente"""
    file = FileAttente(
        id=_generer_id_file(),
        nombre_personnes=nombre_personnes,
        nom_client=nom_client,
        telephone=telephone
    )
    _FILES_ATTENTE[file.id] = file
    return file


def get_file_attente() -> List[FileAttente]:
    """Liste la file d'attente"""
    files = list(_FILES_ATTENTE.values())
    return [f for f in files if f.statut == "EN_ATTENTE"]


def placer_client(file_id: str, table_numero: str) -> FileAttente:
    """Place un client de la file d'attente à une table"""
    file = _FILES_ATTENTE.get(file_id)
    if not file:
        raise ValueError(f"File {file_id} introuvable")
    
    table = get_table(table_numero)
    if not table:
        raise ValueError(f"Table {table_numero} introuvable")
    
    if table.capacite < file.nombre_personnes:
        raise ValueError(f"Table {table_numero} trop petite ({table.capacite} places max)")
    
    file.statut = "PLACE"
    file.table_assigned = table_numero
    
    return file


# ========== GESTION DES PRODUITS (STOCK) ==========

def ajouter_produit(produit: ProduitRestaurant) -> ProduitRestaurant:
    """Ajoute un nouveau produit au stock"""
    if produit.id in _PRODUITS:
        raise ValueError(f"Produit {produit.id} existe déjà")
    _PRODUITS[produit.id] = produit
    return produit


def get_produit(produit_id: str) -> Optional[ProduitRestaurant]:
    """Récupère un produit par son ID"""
    return _PRODUITS.get(produit_id)


def get_produit_by_nom(nom: str) -> Optional[ProduitRestaurant]:
    """Récupère un produit par son nom"""
    for produit in _PRODUITS.values():
        if produit.nom.lower() == nom.lower():
            return produit
    return None


def lister_produits(
    categorie: Optional[CategorieProduit] = None,
    actif: bool = True
) -> List[ProduitRestaurant]:
    """Liste les produits avec filtres"""
    resultats = [p for p in _PRODUITS.values() if p.actif == actif]
    
    if categorie:
        resultats = [p for p in resultats if p.categorie == categorie]
    
    return sorted(resultats, key=lambda x: x.nom)


def modifier_produit(
    produit_id: str,
    nom: Optional[str] = None,
    prix_vente: Optional[float] = None,
    prix_achat: Optional[float] = None,
    seuil_alerte: Optional[float] = None,
    description: Optional[str] = None
) -> Optional[ProduitRestaurant]:
    """Modifie un produit"""
    produit = get_produit(produit_id)
    if not produit:
        return None
    
    if nom:
        produit.nom = nom
    if prix_vente is not None:
        produit.prix_vente = prix_vente
    if prix_achat is not None:
        produit.prix_achat = prix_achat
    if seuil_alerte is not None:
        produit.seuil_alerte = seuil_alerte
    if description is not None:
        produit.description = description
    
    return produit


def supprimer_produit(produit_id: str) -> bool:
    """Supprime un produit (soft delete)"""
    produit = get_produit(produit_id)
    if produit:
        produit.actif = False
        return True
    return False


def entree_stock(
    produit_id: str,
    quantite: float,
    raison: RaisonMouvementStock,
    reference: Optional[str] = None,
    utilisateur: Optional[str] = None
) -> Optional[MouvementStockRestaurant]:
    """Ajoute du stock (achat, retour)"""
    produit = get_produit(produit_id)
    if not produit:
        raise ValueError(f"Produit {produit_id} introuvable")
    
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    
    mouvement = MouvementStockRestaurant(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        quantite=quantite,
        type_mouvement=TypeMouvementStock.ENTREE,
        raison=raison,
        reference=reference,
        utilisateur=utilisateur
    )
    
    produit.quantite_stock += quantite
    _MOUVEMENTS.append(mouvement)
    
    return mouvement


def sortie_stock(
    produit_id: str,
    quantite: float,
    raison: RaisonMouvementStock,
    reference: Optional[str] = None,
    utilisateur: Optional[str] = None
) -> Optional[MouvementStockRestaurant]:
    """Retire du stock (commande, perte, casse)"""
    produit = get_produit(produit_id)
    if not produit:
        raise ValueError(f"Produit {produit_id} introuvable")
    
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    
    if produit.quantite_stock < quantite:
        raise ValueError(f"Stock insuffisant pour {produit.nom}. Disponible: {produit.quantite_stock}")
    
    mouvement = MouvementStockRestaurant(
        id=_generer_id_mouvement(),
        produit_id=produit_id,
        quantite=quantite,
        type_mouvement=TypeMouvementStock.SORTIE,
        raison=raison,
        reference=reference,
        utilisateur=utilisateur
    )
    
    produit.quantite_stock -= quantite
    _MOUVEMENTS.append(mouvement)
    
    return mouvement


def verifier_stock_produit(produit_id: str, quantite_necessaire: float) -> bool:
    """Vérifie si le stock est suffisant"""
    produit = get_produit(produit_id)
    if not produit:
        return False
    return produit.quantite_stock >= quantite_necessaire


def produits_en_rupture() -> List[ProduitRestaurant]:
    """Liste les produits en rupture de stock"""
    return [p for p in _PRODUITS.values() if p.est_en_rupture and p.actif]


def produits_en_alerte() -> List[ProduitRestaurant]:
    """Liste les produits en alerte stock"""
    return [p for p in _PRODUITS.values() if p.est_en_alerte and p.actif]


def get_valeur_stock() -> float:
    """Calcule la valeur totale du stock"""
    return sum(p.valeur_stock for p in _PRODUITS.values() if p.actif)


def get_mouvements_produit(produit_id: str) -> List[MouvementStockRestaurant]:
    """Liste les mouvements d'un produit"""
    return [m for m in _MOUVEMENTS if m.produit_id == produit_id]


# ========== GESTION DES RECETTES ==========

def ajouter_recette(recette: Recette) -> Recette:
    """Ajoute une nouvelle recette"""
    if recette.id in _RECETTES:
        raise ValueError(f"Recette {recette.id} existe déjà")
    _RECETTES[recette.id] = recette
    return recette


def get_recette(recette_id: str) -> Optional[Recette]:
    """Récupère une recette par son ID"""
    return _RECETTES.get(recette_id)


def get_recette_by_nom(nom: str) -> Optional[Recette]:
    """Récupère une recette par son nom"""
    for recette in _RECETTES.values():
        if recette.nom.lower() == nom.lower():
            return recette
    return None


def lister_recettes(
    type_recette: Optional[TypeRecette] = None,
    actif: Optional[bool] = None
) -> List[Recette]:
    """Liste les recettes avec filtres"""
    resultats = list(_RECETTES.values())
    
    if type_recette:
        resultats = [r for r in resultats if r.type_recette == type_recette]
    if actif is not None:
        resultats = [r for r in resultats if r.actif == actif]
    
    return sorted(resultats, key=lambda x: x.nom)


def modifier_recette(
    recette_id: str,
    nom: Optional[str] = None,
    prix_vente: Optional[float] = None,
    temps_preparation: Optional[int] = None,
    actif: Optional[bool] = None,
    notes: Optional[str] = None
) -> Optional[Recette]:
    """Modifie une recette"""
    recette = get_recette(recette_id)
    if not recette:
        return None
    
    if nom:
        recette.nom = nom
    if prix_vente is not None:
        recette.prix_vente = prix_vente
    if temps_preparation is not None:
        recette.temps_preparation_minutes = temps_preparation
    if actif is not None:
        recette.actif = actif
    if notes:
        recette.notes = notes
    
    return recette


def supprimer_recette(recette_id: str) -> bool:
    """Supprime une recette"""
    if recette_id in _RECETTES:
        del _RECETTES[recette_id]
        return True
    return False


def ajouter_ingredient(recette_id: str, ingredient: Ingredient) -> Optional[Recette]:
    """Ajoute un ingrédient à une recette"""
    recette = get_recette(recette_id)
    if not recette:
        return None
    
    recette.ingredients.append(ingredient)
    return recette


def supprimer_ingredient(recette_id: str, produit_id: str) -> Optional[Recette]:
    """Supprime un ingrédient d'une recette"""
    recette = get_recette(recette_id)
    if not recette:
        return None
    
    recette.ingredients = [i for i in recette.ingredients if i.produit_id != produit_id]
    return recette


def ajouter_etape(recette_id: str, etape: EtapePreparation) -> Optional[Recette]:
    """Ajoute une étape de préparation"""
    recette = get_recette(recette_id)
    if not recette:
        return None
    
    recette.etapes.append(etape)
    return recette


def calculer_cout_revient_recette(recette_id: str) -> float:
    """Calcule le coût de revient d'une recette avec les prix des produits"""
    recette = get_recette(recette_id)
    if not recette:
        return 0.0
    
    produits_ids = list(set(i.produit_id for i in recette.ingredients))
    produits = {pid: get_produit(pid) for pid in produits_ids}
    
    return recette.cout_revient(produits)


def recettes_par_produit(produit_id: str) -> List[Recette]:
    """Trouve toutes les recettes qui utilisent un produit"""
    resultats = []
    for recette in _RECETTES.values():
        for ingredient in recette.ingredients:
            if ingredient.produit_id == produit_id:
                resultats.append(recette)
                break
    return resultats


def production_possible(recette_id: str) -> int:
    """Calcule le nombre de portions possibles avec le stock actuel"""
    recette = get_recette(recette_id)
    if not recette or not recette.ingredients:
        return 0
    
    possible = []
    for ingredient in recette.ingredients:
        produit = get_produit(ingredient.produit_id)
        if produit:
            stock = produit.quantite_stock
            possible.append(int(stock // ingredient.quantite))
        else:
            return 0
    
    return min(possible) if possible else 0


def prix_vente_conseille(recette_id: str, marge_souhaitee: float = 30) -> float:
    """Calcule le prix de vente conseillé pour une marge donnée"""
    cout = calculer_cout_revient_recette(recette_id)
    if cout <= 0:
        return 0.0
    
    return cout / (1 - (marge_souhaitee / 100))


# ========== GESTION DES COMMANDES ==========

def creer_commande(
    type_commande: TypeCommande,
    lignes: List[dict],
    table_numero: str = None,
    client_id: str = None,
    client_nom: str = None,
    serveur_id: str = None,
    notes: str = None
) -> CommandeRestaurant:
    """Crée une nouvelle commande avec vérification stock"""
    
    # Vérifier le stock pour chaque ligne
    for ligne_data in lignes:
        produit = get_produit(ligne_data['produit_id'])
        if not produit:
            raise ValueError(f"Produit {ligne_data['produit_id']} introuvable")
        
        quantite = ligne_data['quantite']
        if not verifier_stock_produit(produit.id, quantite):
            raise ValueError(f"Stock insuffisant pour {produit.nom}. Disponible: {produit.quantite_stock}")
    
    # Créer les lignes de commande
    commande_lignes = []
    for ligne_data in lignes:
        produit = get_produit(ligne_data['produit_id'])
        commande_lignes.append(
            LigneCommande(
                produit_id=ligne_data['produit_id'],
                quantite=ligne_data['quantite'],
                prix_unitaire=produit.prix_vente,
                notes=ligne_data.get('notes')
            )
        )
    
    # Créer la commande
    commande_id = str(uuid.uuid4())[:8]
    commande = CommandeRestaurant(
        id=commande_id,
        table_numero=table_numero,
        type_commande=type_commande,
        lignes=commande_lignes,
        client_id=client_id,
        client_nom=client_nom,
        serveur_id=serveur_id,
        notes=notes
    )
    commande.calculer_total()
    
    # Si commande sur place, mettre à jour la table
    if table_numero and type_commande == TypeCommande.SUR_PLACE:
        table = get_table(table_numero)
        if table:
            table.statut = StatutTable.OCCUPEE
            table.commande_id = commande_id
            table.heure_arrivee = datetime.now()
            table.serveur_id = serveur_id
    
    _COMMANDES[commande_id] = commande
    return commande


def get_commande(commande_id: str) -> Optional[CommandeRestaurant]:
    """Récupère une commande"""
    return _COMMANDES.get(commande_id)


def valider_commande(commande_id: str, utilisateur: str = None) -> CommandeRestaurant:
    """Valide une commande et déduit le stock"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    if commande.statut != StatutCommande.EN_ATTENTE:
        raise ValueError(f"Commande déjà {commande.statut}")
    
    # Déduire le stock pour chaque ligne
    for ligne in commande.lignes:
        sortie_stock(
            produit_id=ligne.produit_id,
            quantite=ligne.quantite,
            raison=RaisonMouvementStock.COMMANDE,
            reference=commande_id,
            utilisateur=utilisateur
        )
    
    commande.statut = StatutCommande.EN_PREPARATION
    return commande


def servir_commande(commande_id: str) -> CommandeRestaurant:
    """Marque une commande comme servie"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    commande.statut = StatutCommande.SERVI
    return commande


def facturer_commande(commande_id: str) -> CommandeRestaurant:
    """Marque une commande comme facturée"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    commande.statut = StatutCommande.FACTURE
    return commande


def annuler_commande(commande_id: str) -> CommandeRestaurant:
    """Annule une commande"""
    commande = get_commande(commande_id)
    if not commande:
        raise ValueError(f"Commande {commande_id} introuvable")
    
    commande.statut = StatutCommande.ANNULE
    return commande


def commandes_en_cours() -> List[CommandeRestaurant]:
    """Liste les commandes en cours"""
    return [
        c for c in _COMMANDES.values()
        if c.statut in [StatutCommande.EN_ATTENTE, StatutCommande.EN_PREPARATION]
    ]

def creer_commande_restaurant():
    pass
# ========== STATISTIQUES ==========

def statistiques_restaurant(date: datetime = None) -> dict:
    """Statistiques du restaurant"""
    if date is None:
        date = datetime.now()
    
    commandes_jour = [c for c in _COMMANDES.values() if c.date_commande.date() == date.date()]
    
    total_commandes = len(commandes_jour)
    total_ca = sum(c.montant_total for c in commandes_jour if c.statut == StatutCommande.FACTURE)
    
    return {
        "date": date.date(),
        "tables_occupees": len(tables_occupees()),
        "tables_libres": len(tables_libres()),
        "total_commandes": total_commandes,
        "chiffre_affaires": total_ca,
        "file_attente": len(get_file_attente()),
        "valeur_stock": get_valeur_stock(),
        "produits_rupture": len(produits_en_rupture()),
        "total_recettes": len(_RECETTES),
    }

def occupation_tables() -> dict:
    """Taux d'occupation des tables"""
    total = len(_TABLES)
    if total == 0:
        return {"taux": 0, "occupees": 0, "libres": 0}
    
    occupees = len(tables_occupees())
    
    return {
        "taux": round(occupees / total * 100, 1),
        "occupees": occupees,
        "libres": len(tables_libres()),
        "total": total
    }

def ajouter_ligne_commande():
    pass

def  get_commande_table():
    pass

def valider_commande_table():
    pass

def servir_table():
    pass
    

def creer_commande_avec_recettes(
    type_commande: TypeCommande,
    lignes: List[dict],
    table_numero: str = None,client_id: str = None,client_nom: str = None,
    serveur_id: str = None,notes: str = None ) -> CommandeRestaurant:
    """
    Crée une nouvelle commande à partir de RECETTES (pas de produits)
    Cette fonction est utilisée par le POS
    """
    
    from apps.restaurant.models import RecetteModel
    
    commande_lignes = []
    montant_total = 0
    
    for ligne_data in lignes:
        recette_id = ligne_data.get('produit_id')
        quantite = ligne_data.get('quantite', 1)
        
        # Récupérer la recette depuis la DB
        try:
            from django.apps import apps
            RecetteModel = apps.get_model('restaurant', 'RecetteModel')
            recette = RecetteModel.objects.get(id=recette_id, actif=True)
        except Exception as e:
            raise ValueError(f"Recette {recette_id} introuvable: {str(e)}")
        
        if not recette.prix_vente:
            raise ValueError(f"Le prix de {recette.nom} n'est pas défini")
        
        prix = float(recette.prix_vente)
        total_ligne = prix * quantite
        montant_total += total_ligne
        
        # Vérifier le stock des ingrédients
        for ingredient in recette.ingredients.all():
            produit = get_produit(ingredient.produit_id)
            if not produit:
                raise ValueError(f"Produit {ingredient.produit_id} introuvable pour la recette {recette.nom}")
            
            quantite_necessaire = ingredient.quantite * quantite
            if not verifier_stock_produit(ingredient.produit_id, quantite_necessaire):
                raise ValueError(f"Stock insuffisant pour {produit.nom}")
        
        commande_lignes.append(
            LigneCommande(
                produit_id=recette_id,
                quantite=quantite,
                prix_unitaire=prix,
                notes=ligne_data.get('notes')
            )
        )
    
    # Créer la commande
    commande_id = str(uuid.uuid4())[:8]
    commande = CommandeRestaurant(
        id=commande_id,
        table_numero=table_numero,
        type_commande=type_commande,
        lignes=commande_lignes,
        client_id=client_id,
        client_nom=client_nom,
        serveur_id=serveur_id,
        notes=notes,
        montant_total=montant_total
    )
    
    # Si commande sur place, mettre à jour la table
    if table_numero and type_commande == TypeCommande.SUR_PLACE:
        table = get_table(table_numero)
        if table:
            table.statut = StatutTable.OCCUPEE
            table.commande_id = commande_id
            table.heure_arrivee = datetime.now()
            table.serveur_id = serveur_id
    
    _COMMANDES[commande_id] = commande
    return commande

    
    