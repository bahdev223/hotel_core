# tests/test_stock.py
"""
Tests unitaires pour le module stock
"""

import pytest
from decimal import Decimal

from hotel_core.stock import Produit, Unite, StatutProduit
from hotel_core.stock.service import (
    ajouter_produit, get_produit, entree_stock, sortie_stock
)


class TestStock:
    """Tests pour la gestion du stock"""
    
    def setup_method(self):
        from hotel_core.stock import service
        service._PRODUITS = {}
        service._MOUVEMENTS = []
    
    def test_ajouter_produit(self):
        """Test d'ajout d'un produit"""
        produit = Produit(
            id="P001",
            nom="Riz",
            categorie="Alimentaire",
            unite=Unite.KG
        )
        ajouter_produit(produit)
        
        assert get_produit("P001") is not None
    
    def test_entree_stock(self):
        """Test entrée en stock"""
        produit = Produit(
            id="P002",
            nom="Sucre",
            categorie="Alimentaire",
            unite=Unite.KG,
            quantite_stock=0
        )
        ajouter_produit(produit)
        
        entree_stock("P002", 50, "Achat initial")
        
        produit_modifie = get_produit("P002")
        assert produit_modifie.quantite_stock == 50
    
    def test_sortie_stock(self):
        """Test sortie de stock"""
        produit = Produit(
            id="P003",
            nom="Farine",
            categorie="Alimentaire",
            unite=Unite.KG,
            quantite_stock=100
        )
        ajouter_produit(produit)
        
        sortie_stock("P003", 20, "Consommation")
        
        produit_modifie = get_produit("P003")
        assert produit_modifie.quantite_stock == 80
    
    def test_sortie_stock_insuffisant(self):
        """Test sortie avec stock insuffisant"""
        produit = Produit(
            id="P004",
            nom="Huile",
            categorie="Alimentaire",
            unite=Unite.L,
            quantite_stock=10
        )
        ajouter_produit(produit)
        
        with pytest.raises(ValueError, match="Stock insuffisant"):
            sortie_stock("P004", 100, "Vente")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
    
    