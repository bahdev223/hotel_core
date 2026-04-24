# tests/test_clients.py
"""
Tests unitaires pour le module clients
"""

import pytest
from datetime import date

from hotel_core.clients import Client, TypeClient, StatutClient
from hotel_core.clients.service import (
    ajouter_client, get_client, lister_clients,
    modifier_client, changer_statut_client, supprimer_client
)


class TestClients:
    """Tests pour la gestion des clients"""
    
    def setup_method(self):
        from hotel_core.clients import service
        service._CLIENTS = []
    
    def test_ajouter_client(self):
        """Test d'ajout d'un client"""
        client = Client(
            id="C001",
            nom="Diallo Amadou",
            telephone="771234567"
        )
        ajouter_client(client)
        
        assert len(lister_clients()) == 1
    
    def test_get_client_existant(self):
        """Test récupération d'un client existant"""
        client = Client("C002", "Sow Fatou", "778765432")
        ajouter_client(client)
        
        resultat = get_client("C002")
        assert resultat is not None
        assert resultat.nom == "Sow Fatou"
    
    def test_modifier_client(self):
        """Test modification d'un client"""
        client = Client("C003", "Ba Oumar", "771112233")
        ajouter_client(client)
        
        modifier_client("C003", telephone="779998877")
        modifie = get_client("C003")
        
        assert modifie.telephone == "779998877"
    
    def test_changer_statut_client(self):
        """Test changement de statut"""
        client = Client("C004", "Ndiaye Awa", "770000111")
        ajouter_client(client)
        
        changer_statut_client("C004", StatutClient.INACTIF)
        modifie = get_client("C004")
        
        assert modifie.statut == StatutClient.INACTIF
    
    def test_lister_clients_par_statut(self):
        """Test filtrage par statut"""
        client1 = Client("C005", "Client1", "111", statut=StatutClient.ACTIF)
        client2 = Client("C006", "Client2", "222", statut=StatutClient.INACTIF)
        
        ajouter_client(client1)
        ajouter_client(client2)
        
        actifs = lister_clients(statut=StatutClient.ACTIF)
        inactifs = lister_clients(statut=StatutClient.INACTIF)
        
        assert len(actifs) == 1
        assert len(inactifs) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
    
    
    