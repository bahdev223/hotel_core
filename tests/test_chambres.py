# tests/test_chambres.py
"""
Tests unitaires pour le module chambres
"""

import pytest
from datetime import date
from decimal import Decimal

from hotel_core.chambres import Chambre, StatutChambre
from hotel_core.chambres.service import (
    ajouter_chambre, get_chambre, lister_chambres,
    changer_statut, supprimer_chambre
)


class TestChambres:
    """Tests pour la gestion des chambres"""
    
    def setup_method(self):
        """Initialisation avant chaque test"""
        # Nettoyer les chambres existantes
        global _CHAMBRES
        from hotel_core.chambres import service
        service._CHAMBRES = []
    
    def test_ajouter_chambre(self):
        """Test d'ajout d'une chambre"""
        chambre = Chambre(
            numero="101",
            type_chambre="VIP",
            prix=150000
        )
        ajouter_chambre(chambre)
        
        assert len(lister_chambres()) == 1
        assert lister_chambres()[0].numero == "101"
    
    def test_get_chambre_existante(self):
        """Test récupération d'une chambre existante"""
        chambre = Chambre("102", "STANDARD", 80000)
        ajouter_chambre(chambre)
        
        resultat = get_chambre("102")
        assert resultat is not None
        assert resultat.type_chambre == "STANDARD"
    
    def test_get_chambre_inexistante(self):
        """Test récupération d'une chambre inexistante"""
        with pytest.raises(ValueError, match="Chambre 999 introuvable"):
            get_chambre("999")
    
    def test_changer_statut(self):
        """Test changement de statut"""
        chambre = Chambre("103", "SUITE", 250000)
        ajouter_chambre(chambre)
        
        changer_statut("103", StatutChambre.OCCUPEE)
        chambre_modifiee = get_chambre("103")
        
        assert chambre_modifiee.statut == StatutChambre.OCCUPEE
    
    def test_lister_chambres_par_statut(self):
        """Test filtrage par statut"""
        chambre1 = Chambre("201", "VIP", 150000, StatutChambre.LIBRE)
        chambre2 = Chambre("202", "VIP", 150000, StatutChambre.OCCUPEE)
        
        ajouter_chambre(chambre1)
        ajouter_chambre(chambre2)
        
        libres = lister_chambres(StatutChambre.LIBRE)
        occupees = lister_chambres(StatutChambre.OCCUPEE)
        
        assert len(libres) == 1
        assert len(occupees) == 1
    
    def test_supprimer_chambre(self):
        """Test suppression d'une chambre"""
        chambre = Chambre("301", "STANDARD", 80000)
        ajouter_chambre(chambre)
        
        assert len(lister_chambres()) == 1
        
        supprimer_chambre("301")
        assert len(lister_chambres()) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
    
    
    