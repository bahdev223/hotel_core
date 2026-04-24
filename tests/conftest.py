# tests/conftest.py
"""
Configuration commune pour tous les tests
"""

import pytest
from decimal import Decimal
from datetime import date


@pytest.fixture
def sample_chambre():
    from hotel_core.chambres import Chambre, StatutChambre
    return Chambre("101", "VIP", 150000, StatutChambre.LIBRE)


@pytest.fixture
def sample_client():
    from hotel_core.clients import Client, TypeClient
    return Client("C001", "Diallo Amadou", "771234567")


@pytest.fixture
def sample_produit():
    from hotel_core.stock import Produit, Unite
    return Produit(
        id="P001",
        nom="Riz",
        categorie="Alimentaire",
        unite=Unite.KG,
        quantite_stock=100
    )


@pytest.fixture
def sample_immobilisation():
    from hotel_core.immobilisations import Immobilisation, TypeBien
    return Immobilisation(
        id="I001",
        code="TEST-001",
        libelle="Bien de test",
        type_bien=TypeBien.MATERIEL,
        date_acquisition=date(2024, 1, 1),
        valeur_achat=Decimal("100000"),
        duree_ans=5
    )
    
    