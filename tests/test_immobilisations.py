# tests/test_immobilisations.py
"""
Tests unitaires pour le module immobilisations
"""

import pytest
from datetime import date, timedelta
from decimal import Decimal

from hotel_core.immobilisations import (
    Immobilisation, TypeBien, MethodeAmortissement, StatutBien,
    ajouter_immobilisation, get_immobilisation, lister_immobilisations,
    generer_ecritures_amortissement, valeur_totale_immobilisations
)


class TestImmobilisations:
    """Tests pour la gestion des immobilisations"""
    
    def setup_method(self):
        from hotel_core.immobilisations import service
        service._IMMOBILISATIONS = {}
        service._CESSIONS = {}
    
    def test_ajouter_immobilisation(self):
        """Test d'ajout d'une immobilisation"""
        bien = Immobilisation(
            id="I001",
            code="CLIM-001",
            libelle="Climatiseur",
            type_bien=TypeBien.MATERIEL,
            date_acquisition=date(2024, 1, 1),
            valeur_achat=Decimal("350000"),
            duree_ans=5
        )
        ajouter_immobilisation(bien)
        
        assert get_immobilisation("I001") is not None
    
    def test_amortissement_mensuel(self):
        """Test calcul amortissement mensuel"""
        bien = Immobilisation(
            id="I002",
            code="ORDI-001",
            libelle="Ordinateur",
            type_bien=TypeBien.INFORMATIQUE,
            date_acquisition=date(2024, 1, 1),
            valeur_achat=Decimal("600000"),
            duree_ans=3
        )
        
        # 600000 / 3 ans = 200000 par an / 12 = 16666.67 par mois
        assert bien.amortissement_mensuel == Decimal("16666.67")
    
    def test_valeur_nette_comptable(self):
        """Test calcul valeur nette comptable"""
        bien = Immobilisation(
            id="I003",
            code="MOB-001",
            libelle="Bureau",
            type_bien=TypeBien.MOBILIER,
            date_acquisition=date(2024, 1, 1),
            valeur_achat=Decimal("120000"),
            duree_ans=5
        )
        
        # Après 6 mois
        date_calcul = date(2024, 7, 1)
        vnc = bien.valeur_nette_comptable(date_calcul)
        
        # Amortissement mensuel: 120000/5/12 = 2000
        # 6 mois = 12000
        # VNC = 120000 - 12000 = 108000
        assert vnc == Decimal("108000")
    
    def test_generer_ecritures_amortissement(self):
        """Test génération écritures d'amortissement"""
        bien = Immobilisation(
            id="I004",
            code="VEH-001",
            libelle="Voiture",
            type_bien=TypeBien.VEHICULE,
            date_acquisition=date(2024, 1, 1),
            valeur_achat=Decimal("5000000"),
            duree_ans=5
        )
        ajouter_immobilisation(bien)
        
        ecritures = generer_ecritures_amortissement(date(2024, 2, 1))
        
        assert len(ecritures) == 1
        assert ecritures[0].montant == bien.amortissement_mensuel
    
    def test_valeur_totale_immobilisations(self):
        """Test valeur totale des immobilisations"""
        bien1 = Immobilisation(
            id="I005", code="A001", libelle="Bien1",
            type_bien=TypeBien.MATERIEL,
            date_acquisition=date(2024, 1, 1),
            valeur_achat=Decimal("100000"),
            duree_ans=5
        )
        bien2 = Immobilisation(
            id="I006", code="A002", libelle="Bien2",
            type_bien=TypeBien.MATERIEL,
            date_acquisition=date(2024, 1, 1),
            valeur_achat=Decimal("200000"),
            duree_ans=5
        )
        
        ajouter_immobilisation(bien1)
        ajouter_immobilisation(bien2)
        
        total = valeur_totale_immobilisations(date(2024, 1, 1))
        assert total == Decimal("300000")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
    
    
    