# hotel_core/noyau/moteur.py
"""
Moteur central de l'ERP hôtelier
Orchestre tous les modules métier
"""

from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import List, Optional, Dict, Any
from dataclasses import dataclass

from .exceptions import (
    ChambreIndisponibleError,
    ChambreInexistanteError,
    ClientInexistantError,
    ReservationConflitError,
    StockInsuffisantError,
    ProduitInexistantError
)


@dataclass
class CheckinResult:
    """Résultat d'un check-in"""
    success: bool
    reservation_id: str
    chambre_numero: str
    client_nom: str
    message: str


@dataclass
class CheckoutResult:
    """Résultat d'un check-out"""
    success: bool
    reservation_id: str
    montant_total: Decimal
    message: str


class MoteurHotel:
    """
    Moteur central de l'ERP hôtelier
    Point d'entrée unique pour toutes les opérations métier
    """
    
    def __init__(self):
        """Initialise le moteur avec tous les services"""
        # Imports tardifs pour éviter les dépendances circulaires
        from hotel_core.chambres.service import (
            lister_chambres, get_chambre, changer_statut
        )
        from hotel_core.chambres.modele import StatutChambre
        
        from hotel_core.clients.service import (
            get_client, lister_clients
        )
        
        from hotel_core.reservations.service import (
            get_reservation, lister_reservations, 
            est_disponible, ajouter_reservation,
            annuler_reservation, terminer_reservation
        )
        
        from hotel_core.facturation.service import (
            facturer_sejour, facturer_commande_restaurant,
            facturer_commande_bar, facturer_reservation_salle
        )
        
        from hotel_core.stock.service import (
            get_produit, sortie_stock, entree_stock
        )
        
        from hotel_core.restaurant.service import (
            creer_commande as creer_commande_resto,
            changer_statut_commande
        )
        
        from hotel_core.bar.service import (
            creer_commande_bar
        )
        
        # Services publics
        self.chambres = {
            'lister': lister_chambres,
            'get': get_chambre,
            'changer_statut': changer_statut,
            'StatutChambre': StatutChambre
        }
        
        self.clients = {
            'get': get_client,
            'lister': lister_clients
        }
        
        self.reservations = {
            'get': get_reservation,
            'lister': lister_reservations,
            'est_disponible': est_disponible,
            'ajouter': ajouter_reservation,
            'annuler': annuler_reservation,
            'terminer': terminer_reservation
        }
        
        self.facturation = {
            'facturer_sejour': facturer_sejour,
            'facturer_restaurant': facturer_commande_restaurant,
            'facturer_bar': facturer_commande_bar,
            'facturer_salle': facturer_reservation_salle
        }
        
        self.stock = {
            'get': get_produit,
            'sortie': sortie_stock,
            'entree': entree_stock
        }
        
        self.restaurant = {
            'creer_commande': creer_commande_resto,
            'changer_statut': changer_statut_commande
        }
        
        self.bar = {
            'creer_commande': creer_commande_bar
        }
    
    # ========== CHECK-IN / CHECK-OUT ==========
    
    def checkin(self, reservation_id: str) -> CheckinResult:
        """
        Enregistre l'arrivée d'un client
        
        Args:
            reservation_id: ID de la réservation
            
        Returns:
            CheckinResult avec les détails du check-in
        """
        try:
            # 1. Récupérer la réservation
            reservation = self.reservations['get'](reservation_id)
            if not reservation:
                return CheckinResult(
                    success=False,
                    reservation_id=reservation_id,
                    chambre_numero="",
                    client_nom="",
                    message=f"Réservation {reservation_id} introuvable"
                )
            
            # 2. Vérifier que la chambre est disponible
            if not self.reservations['est_disponible'](
                reservation.chambre_numero,
                reservation.date_debut,
                reservation.date_fin
            ):
                return CheckinResult(
                    success=False,
                    reservation_id=reservation_id,
                    chambre_numero=reservation.chambre_numero,
                    client_nom="",
                    message=f"Chambre {reservation.chambre_numero} non disponible"
                )
            
            # 3. Récupérer le client
            client = self.clients['get'](reservation.client_id)
            client_nom = client.nom if client else "Inconnu"
            
            # 4. Changer le statut de la chambre à OCCUPEE
            self.chambres['changer_statut'](
                reservation.chambre_numero,
                self.chambres['StatutChambre'].OCCUPEE
            )
            
            return CheckinResult(
                success=True,
                reservation_id=reservation_id,
                chambre_numero=reservation.chambre_numero,
                client_nom=client_nom,
                message=f"Check-in réussi pour {client_nom} dans la chambre {reservation.chambre_numero}"
            )
            
        except Exception as e:
            return CheckinResult(
                success=False,
                reservation_id=reservation_id,
                chambre_numero="",
                client_nom="",
                message=f"Erreur lors du check-in: {str(e)}"
            )
    
    def checkout(self, reservation_id: str) -> CheckoutResult:
        """
        Enregistre le départ d'un client et génère la facture
        
        Args:
            reservation_id: ID de la réservation
            
        Returns:
            CheckoutResult avec le montant total
        """
        try:
            # 1. Récupérer la réservation
            reservation = self.reservations['get'](reservation_id)
            if not reservation:
                return CheckoutResult(
                    success=False,
                    reservation_id=reservation_id,
                    montant_total=Decimal(0),
                    message=f"Réservation {reservation_id} introuvable"
                )
            
            # 2. Récupérer la chambre pour le prix
            chambre = self.chambres['get'](reservation.chambre_numero)
            
            # 3. Calculer le nombre de nuits
            nombre_nuits = (reservation.date_fin - reservation.date_debut).days
            
            # 4. Générer la facture
            facture = self.facturation['facturer_sejour'](
                client_id=reservation.client_id,
                reservation_id=reservation_id,
                chambre_numero=reservation.chambre_numero,
                date_debut=reservation.date_debut,
                date_fin=reservation.date_fin,
                prix_nuit=chambre.prix
            )
            
            # 5. Terminer la réservation
            self.reservations['terminer'](reservation_id)
            
            # 6. Changer le statut de la chambre à NETTOYAGE
            self.chambres['changer_statut'](
                reservation.chambre_numero,
                self.chambres['StatutChambre'].NETTOYAGE
            )
            
            return CheckoutResult(
                success=True,
                reservation_id=reservation_id,
                montant_total=facture.montant_ttc if facture else Decimal(0),
                message=f"Check-out réussi. Montant total: {facture.montant_ttc if facture else 0} FCFA"
            )
            
        except Exception as e:
            return CheckoutResult(
                success=False,
                reservation_id=reservation_id,
                montant_total=Decimal(0),
                message=f"Erreur lors du check-out: {str(e)}"
            )
    
    # ========== ROOM SERVICE ==========
    
    def room_service(self, chambre_numero: str, commande_data: dict) -> Dict:
        """
        Commande room service pour une chambre
        
        Args:
            chambre_numero: Numéro de la chambre
            commande_data: Données de la commande
            
        Returns:
            Dictionnaire avec le résultat
        """
        try:
            # 1. Vérifier que la chambre existe et est occupée
            chambre = self.chambres['get'](chambre_numero)
            if not chambre:
                return {"success": False, "message": f"Chambre {chambre_numero} introuvable"}
            
            if chambre.statut != self.chambres['StatutChambre'].OCCUPEE:
                return {"success": False, "message": f"Chambre {chambre_numero} non occupée"}
            
            # 2. Créer la commande restaurant en room service
            commande = self.restaurant['creer_commande'](
                commande_data
            )
            
            return {
                "success": True,
                "commande_id": commande.id,
                "message": f"Commande room service créée pour la chambre {chambre_numero}"
            }
            
        except Exception as e:
            return {"success": False, "message": str(e)}
    
    # ========== CONSOMMATION STOCK ==========
    
    def consommer_stock(self, produit_code: str, quantite: float, raison: str) -> Dict:
        """
        Consomme du stock (interne ou vente)
        
        Args:
            produit_code: Code du produit
            quantite: Quantité à consommer
            raison: Raison de la consommation
            
        Returns:
            Dictionnaire avec le résultat
        """
        try:
            produit = self.stock['get'](produit_code)
            if not produit:
                return {"success": False, "message": f"Produit {produit_code} introuvable"}
            
            mouvement = self.stock['sortie'](
                produit_id=produit_code,
                quantite=quantite,
                raison=raison
            )
            
            return {
                "success": True,
                "mouvement_id": mouvement.id,
                "message": f"Consommation de {quantite} {produit.unite} de {produit.nom}"
            }
            
        except StockInsuffisantError as e:
            return {"success": False, "message": str(e)}
        except Exception as e:
            return {"success": False, "message": str(e)}
    
    # ========== STATISTIQUES ==========
    
    def get_statistiques_journalieres(self, date_jour: date = None) -> Dict:
        """
        Récupère les statistiques pour une journée
        
        Args:
            date_jour: Date cible (par défaut aujourd'hui)
            
        Returns:
            Dictionnaire des statistiques
        """
        if date_jour is None:
            date_jour = date.today()
        
        # Taux d'occupation
        toutes_chambres = self.chambres['lister']()
        chambres_occupees = [
            c for c in toutes_chambres 
            if c.statut == self.chambres['StatutChambre'].OCCUPEE
        ]
        
        taux_occupation = len(chambres_occupees) / len(toutes_chambres) * 100 if toutes_chambres else 0
        
        # Réservations du jour
        reservations_jour = self.reservations['lister']()
        reservations_actives = [
            r for r in reservations_jour 
            if r.date_debut <= date_jour <= r.date_fin
        ]
        
        return {
            "date": date_jour,
            "taux_occupation": round(taux_occupation, 2),
            "chambres_occupees": len(chambres_occupees),
            "total_chambres": len(toutes_chambres),
            "reservations_actives": len(reservations_actives),
            "chambres_libres": len([c for c in toutes_chambres if c.statut == self.chambres['StatutChambre'].LIBRE]),
            "chambres_nettoyage": len([c for c in toutes_chambres if c.statut == self.chambres['StatutChambre'].NETTOYAGE])
        }
    
    def get_occupation_previsionnelle(self, jours: int = 30) -> List[Dict]:
        """
        Calcule l'occupation prévisionnelle pour les J jours à venir
        
        Args:
            jours: Nombre de jours à prévoir
            
        Returns:
            Liste des occupations par jour
        """
        resultats = []
        aujourdhui = date.today()
        
        for i in range(jours):
            date_cible = aujourdhui + timedelta(days=i)
            
            reservations = self.reservations['lister']()
            chambres_reservees = len([
                r for r in reservations 
                if r.date_debut <= date_cible <= r.date_fin
            ])
            
            resultats.append({
                "date": date_cible,
                "reservations": chambres_reservees
            })
        
        return resultats
    
    