# hotel_core/noyau/exceptions.py
"""
Exceptions centralisées pour tout hotel_core
"""

class HotelCoreError(Exception):
    """Exception de base pour hotel_core"""
    pass


# ========== CHAMBRES ==========
class ChambreError(HotelCoreError):
    """Exception liée aux chambres"""
    pass

class ChambreIndisponibleError(ChambreError):
    """Chambre non disponible pour la période demandée"""
    pass

class ChambreInexistanteError(ChambreError):
    """Chambre introuvable"""
    pass

class ChambreDejaOccupeeError(ChambreError):
    """Chambre déjà occupée"""
    pass


# ========== RESERVATIONS ==========
class ReservationError(HotelCoreError):
    """Exception liée aux réservations"""
    pass

class ReservationConflitError(ReservationError):
    """Conflit de dates pour la réservation"""
    pass

class ReservationInexistanteError(ReservationError):
    """Réservation introuvable"""
    pass


# ========== CLIENTS ==========
class ClientError(HotelCoreError):
    """Exception liée aux clients"""
    pass

class ClientInexistantError(ClientError):
    """Client introuvable"""
    pass

class ClientBlacklistError(ClientError):
    """Client blacklisté, réservation impossible"""
    pass


# ========== STOCK ==========
class StockError(HotelCoreError):
    """Exception liée au stock"""
    pass

class StockInsuffisantError(StockError):
    """Stock insuffisant pour la quantité demandée"""
    pass

class ProduitInexistantError(StockError):
    """Produit introuvable"""
    pass


# ========== FACTURATION ==========
class FacturationError(HotelCoreError):
    """Exception liée à la facturation"""
    pass

class PaiementInsuffisantError(FacturationError):
    """Montant payé insuffisant"""
    pass

class FactureInexistanteError(FacturationError):
    """Facture introuvable"""
    pass


# ========== RESTAURANT / BAR ==========
class CommandeError(HotelCoreError):
    """Exception liée aux commandes"""
    pass

class CommandeInexistanteError(CommandeError):
    """Commande introuvable"""
    pass

class RecetteInexistanteError(CommandeError):
    """Recette introuvable"""
    pass
