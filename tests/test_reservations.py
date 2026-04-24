# tests/test_reservations.py
"""
Tests unitaires pour le module reservations
"""

import pytest
from datetime import date, timedelta

from hotel_core.chambres import Chambre, StatutChambre
from hotel_core.clients import Client
from hotel_core.reservations import Reservation, StatutReservation
from hotel_core.reservations.service import (
    ajouter_reservation, get_reservation, lister_reservations,
    annuler_reservation, terminer_reservation, est_disponible
)


class TestReservations:
    """Tests pour la gestion des réservations"""
    
    def setup_method(self):
        from hotel_core.chambres import service as ch_service
        from hotel_core.clients import service as cl_service
        from hotel_core.reservations import service as res_service
        
        ch_service._CHAMBRES = []
        cl_service._CLIENTS = []
        res_service._RESERVATIONS = []
        
        # Créer une chambre de test
        self.chambre = Chambre("101", "VIP", 150000)
        ch_service.ajouter_chambre(self.chambre)
        
        # Créer un client de test
        self.client = Client("C001", "Diallo Amadou", "771234567")
        cl_service.ajouter_client(self.client)
    
    def test_ajouter_reservation(self):
        """Test d'ajout d'une réservation"""
        reservation = Reservation(
            id="RES001",
            chambre_numero="101",
            client_id="C001",
            date_debut=date.today() + timedelta(days=1),
            date_fin=date.today() + timedelta(days=3)
        )
        
        resultat = ajouter_reservation(reservation)
        assert resultat.id == "RES001"
        assert len(lister_reservations()) == 1
    
    def test_est_disponible(self):
        """Test vérification disponibilité"""
        reservation = Reservation(
            id="RES002",
            chambre_numero="101",
            client_id="C001",
            date_debut=date.today() + timedelta(days=5),
            date_fin=date.today() + timedelta(days=7)
        )
        ajouter_reservation(reservation)
        
        # La chambre doit être disponible en dehors des dates
        disponible = est_disponible(
            "101",
            date.today() + timedelta(days=8),
            date.today() + timedelta(days=10)
        )
        assert disponible is True
    
    def test_annuler_reservation(self):
        """Test annulation d'une réservation"""
        reservation = Reservation(
            id="RES003",
            chambre_numero="101",
            client_id="C001",
            date_debut=date.today() + timedelta(days=10),
            date_fin=date.today() + timedelta(days=12)
        )
        ajouter_reservation(reservation)
        
        annuler_reservation("RES003")
        annulee = get_reservation("RES003")
        
        assert annulee.statut == StatutReservation.ANNULEE


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
    
    