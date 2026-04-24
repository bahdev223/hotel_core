# hotel_core/noyau/__init__.py
"""
Noyau central de l'ERP hôtelier
Contient le moteur principal et les exceptions centralisées
"""

from .moteur import MoteurHotel, CheckinResult, CheckoutResult
from .exceptions import (
    HotelCoreError,
    ChambreError,
    ChambreIndisponibleError,
    ChambreInexistanteError,
    ChambreDejaOccupeeError,
    ReservationError,
    ReservationConflitError,
    ReservationInexistanteError,
    ClientError,
    ClientInexistantError,
    ClientBlacklistError,
    StockError,
    StockInsuffisantError,
    ProduitInexistantError,
    FacturationError,
    PaiementInsuffisantError,
    FactureInexistanteError,
    CommandeError,
    CommandeInexistanteError,
    RecetteInexistanteError
)

__all__ = [
    # Moteur
    "MoteurHotel",
    "CheckinResult",
    "CheckoutResult",
    
    # Exceptions
    "HotelCoreError",
    "ChambreError",
    "ChambreIndisponibleError",
    "ChambreInexistanteError",
    "ChambreDejaOccupeeError",
    "ReservationError",
    "ReservationConflitError",
    "ReservationInexistanteError",
    "ClientError",
    "ClientInexistantError",
    "ClientBlacklistError",
    "StockError",
    "StockInsuffisantError",
    "ProduitInexistantError",
    "FacturationError",
    "PaiementInsuffisantError",
    "FactureInexistanteError",
    "CommandeError",
    "CommandeInexistanteError",
    "RecetteInexistanteError"
]

