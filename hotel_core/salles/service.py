from typing import List, Optional, Dict
from datetime import datetime, timedelta
from .modele import Salle, ReservationSalle, TypeSalle, StatutSalle, StatutReservationSalle

_SALLES: Dict[str, Salle] = {}
_RESERVATIONS: Dict[str, ReservationSalle] = {}

# ========== GESTION SALLES ==========

def ajouter_salle(salle: Salle) -> Salle:
    """Ajoute une nouvelle salle"""
    if salle.id in _SALLES:
        raise ValueError(f"Salle {salle.id} existe déjà")
    
    _SALLES[salle.id] = salle
    return salle

def get_salle(salle_id: str) -> Salle:
    """Récupère une salle par son ID"""
    if salle_id not in _SALLES:
        raise ValueError(f"Salle {salle_id} introuvable")
    return _SALLES[salle_id]

def get_salle_by_nom(nom: str) -> Optional[Salle]:
    """Récupère une salle par son nom"""
    for salle in _SALLES.values():
        if salle.nom.lower() == nom.lower():
            return salle
    return None

def lister_salles(
    type_salle: Optional[TypeSalle] = None,
    statut: Optional[StatutSalle] = None,
    capacite_min: Optional[int] = None,
    equipement: Optional[str] = None
) -> List[Salle]:
    """Liste les salles avec filtres"""
    resultats = list(_SALLES.values())
    
    if type_salle:
        resultats = [s for s in resultats if s.type_salle == type_salle]
    
    if statut:
        resultats = [s for s in resultats if s.statut == statut]
    
    if capacite_min:
        resultats = [s for s in resultats if s.capacite >= capacite_min]
    
    if equipement:
        resultats = [s for s in resultats if equipement in s.equipements]
    
    return resultats

def modifier_salle(
    salle_id: str,
    nom: Optional[str] = None,
    capacite: Optional[int] = None,
    prix_heure: Optional[float] = None,
    equipements: Optional[List[str]] = None,
    description: Optional[str] = None,
    surface_m2: Optional[float] = None
) -> Salle:
    """Modifie une salle"""
    salle = get_salle(salle_id)
    
    if nom:
        salle.nom = nom
    if capacite:
        salle.capacite = capacite
    if prix_heure:
        salle.prix_heure = prix_heure
    if equipements is not None:
        salle.equipements = equipements
    if description:
        salle.description = description
    if surface_m2:
        salle.surface_m2 = surface_m2
    
    return salle

def changer_statut_salle(salle_id: str, nouveau_statut: StatutSalle) -> Salle:
    """Change le statut d'une salle"""
    salle = get_salle(salle_id)
    salle.statut = nouveau_statut
    return salle

def supprimer_salle(salle_id: str) -> None:
    """Supprime une salle"""
    if salle_id not in _SALLES:
        raise ValueError(f"Salle {salle_id} introuvable")
    
    # Vérifier s'il y a des réservations futures
    reservations_futures = [
        r for r in _RESERVATIONS.values()
        if r.salle_id == salle_id and r.date_debut > datetime.now()
    ]
    
    if reservations_futures:
        raise ValueError(f"Impossible de supprimer: {len(reservations_futures)} réservation(s) future(s)")
    
    del _SALLES[salle_id]

# ========== GESTION RÉSERVATIONS ==========

def reserver_salle(reservation: ReservationSalle) -> ReservationSalle:
    """Crée une nouvelle réservation de salle"""
    if reservation.id in _RESERVATIONS:
        raise ValueError(f"Réservation {reservation.id} existe déjà")
    
    # Vérifier que la salle existe
    salle = get_salle(reservation.salle_id)
    
    # Vérifier les dates
    if reservation.date_debut >= reservation.date_fin:
        raise ValueError("La date de début doit être avant la date de fin")
    
    if reservation.date_debut < datetime.now():
        raise ValueError("La date de début ne peut pas être dans le passé")
    
    # Vérifier disponibilité
    if not salle_disponible(
        reservation.salle_id,
        reservation.date_debut,
        reservation.date_fin
    ):
        raise ValueError(f"Salle {salle.nom} non disponible sur cette période")
    
    # Calculer le montant total
    duree_heures = (reservation.date_fin - reservation.date_debut).total_seconds() / 3600
    reservation.montant_total = duree_heures * salle.prix_heure
    
    # Réserver la salle
    _RESERVATIONS[reservation.id] = reservation
    changer_statut_salle(reservation.salle_id, StatutSalle.RESERVEE)
    
    return reservation

def get_reservation_salle(reservation_id: str) -> ReservationSalle:
    """Récupère une réservation par son ID"""
    if reservation_id not in _RESERVATIONS:
        raise ValueError(f"Réservation {reservation_id} introuvable")
    return _RESERVATIONS[reservation_id]

def lister_reservations_salles(
    salle_id: Optional[str] = None,
    client_id: Optional[str] = None,
    statut: Optional[StatutReservationSalle] = None,
    date_debut: Optional[datetime] = None,
    date_fin: Optional[datetime] = None
) -> List[ReservationSalle]:
    """Liste les réservations avec filtres"""
    resultats = list(_RESERVATIONS.values())
    
    if salle_id:
        resultats = [r for r in resultats if r.salle_id == salle_id]
    
    if client_id:
        resultats = [r for r in resultats if r.client_id == client_id]
    
    if statut:
        resultats = [r for r in resultats if r.statut == statut]
    
    if date_debut:
        resultats = [r for r in resultats if r.date_debut >= date_debut]
    
    if date_fin:
        resultats = [r for r in resultats if r.date_fin <= date_fin]
    
    return sorted(resultats, key=lambda x: x.date_debut)

def annuler_reservation_salle(reservation_id: str) -> ReservationSalle:
    """Annule une réservation de salle"""
    reservation = get_reservation_salle(reservation_id)
    
    if reservation.statut == StatutReservationSalle.TERMINEE:
        raise ValueError("Réservation déjà terminée, ne peut pas être annulée")
    
    if reservation.date_debut < datetime.now():
        raise ValueError("Réservation déjà commencée, ne peut pas être annulée")
    
    reservation.statut = StatutReservationSalle.ANNULEE
    
    # Vérifier s'il y a d'autres réservations pour cette salle
    autres_reservations = [
        r for r in _RESERVATIONS.values()
        if r.salle_id == reservation.salle_id
        and r.id != reservation_id
        and r.statut == StatutReservationSalle.CONFIRMEE
        and r.date_debut > datetime.now()
    ]
    
    # Si plus aucune réservation future, libérer la salle
    if not autres_reservations:
        changer_statut_salle(reservation.salle_id, StatutSalle.LIBRE)
    
    return reservation

def terminer_reservation_salle(reservation_id: str) -> ReservationSalle:
    """Termine une réservation (fin d'événement)"""
    reservation = get_reservation_salle(reservation_id)
    
    if reservation.statut == StatutReservationSalle.TERMINEE:
        raise ValueError("Réservation déjà terminée")
    
    reservation.statut = StatutReservationSalle.TERMINEE
    changer_statut_salle(reservation.salle_id, StatutSalle.LIBRE)
    
    return reservation

def salle_disponible(
    salle_id: str,
    date_debut: datetime,
    date_fin: datetime
) -> bool:
    """Vérifie si une salle est disponible sur une période"""
    salle = get_salle(salle_id)
    
    # Si la salle est en maintenance, pas disponible
    if salle.statut == StatutSalle.MAINTENANCE:
        return False
    
    # Vérifier les réservations existantes
    for reservation in _RESERVATIONS.values():
        if reservation.salle_id != salle_id:
            continue
        
        if reservation.statut in [StatutReservationSalle.ANNULEE, StatutReservationSalle.TERMINEE]:
            continue
        
        # Vérifier chevauchement
        if not (date_fin <= reservation.date_debut or date_debut >= reservation.date_fin):
            return False
    
    return True

def salles_disponibles(
    date_debut: datetime,
    date_fin: datetime,
    capacite_min: Optional[int] = None,
    type_salle: Optional[TypeSalle] = None
) -> List[Salle]:
    """Liste les salles disponibles sur une période"""
    disponibles = []
    
    for salle in _SALLES.values():
        if salle.statut == StatutSalle.MAINTENANCE:
            continue
        
        if capacite_min and salle.capacite < capacite_min:
            continue
        
        if type_salle and salle.type_salle != type_salle:
            continue
        
        if salle_disponible(salle.id, date_debut, date_fin):
            disponibles.append(salle)
    
    return disponibles

# ========== RAPPORTS ==========

def chiffre_affaires_salles(
    debut: Optional[datetime] = None,
    fin: Optional[datetime] = None
) -> float:
    """Calcule le CA des réservations de salles"""
    total = 0.0
    
    for reservation in _RESERVATIONS.values():
        if reservation.statut == StatutReservationSalle.CONFIRMEE:
            if debut and reservation.date_debut < debut:
                continue
            if fin and reservation.date_fin > fin:
                continue
            total += reservation.montant_total
    
    return total

def taux_occupation_salles(
    debut: datetime,
    fin: datetime
) -> Dict[str, float]:
    """Calcule le taux d'occupation pour chaque salle"""
    duree_totale = (fin - debut).total_seconds() / 3600
    taux = {}
    
    for salle in _SALLES.values():
        duree_occupee = 0.0
        
        for reservation in _RESERVATIONS.values():
            if reservation.salle_id != salle.id:
                continue
            
            if reservation.statut not in [StatutReservationSalle.ANNULEE]:
                # Calculer la durée d'intersection avec la période
                debut_occ = max(debut, reservation.date_debut)
                fin_occ = min(fin, reservation.date_fin)
                
                if debut_occ < fin_occ:
                    duree_occupee += (fin_occ - debut_occ).total_seconds() / 3600
        
        taux[salle.nom] = (duree_occupee / duree_totale) * 100 if duree_totale > 0 else 0
    
    return taux

def reservations_aujourd_hui() -> List[ReservationSalle]:
    """Liste les réservations pour aujourd'hui"""
    aujourdhui = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    demain = aujourdhui + timedelta(days=1)
    
    return [
        r for r in _RESERVATIONS.values()
        if r.date_debut < demain and r.date_fin > aujourdhui
        and r.statut == StatutReservationSalle.CONFIRMEE
    ]

def prochaines_reservations(nombre: int = 5) -> List[ReservationSalle]:
    """Liste les prochaines réservations à venir"""
    maintenant = datetime.now()
    
    futures = [
        r for r in _RESERVATIONS.values()
        if r.date_debut > maintenant
        and r.statut == StatutReservationSalle.CONFIRMEE
    ]
    
    futures.sort(key=lambda x: x.date_debut)
    return futures[:nombre]

    