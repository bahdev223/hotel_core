from typing import List, Optional
from datetime import date
from .modele import Client, StatutClient, TypeClient

_CLIENTS: List[Client] = []

def ajouter_client(client: Client) -> None:
    """Ajoute un client"""
    # Vérifier si l'ID existe déjà
    try:
        get_client(client.id)
        raise ValueError(f"Client avec ID {client.id} existe déjà")
    except ValueError:
        pass
    
    _CLIENTS.append(client)

def get_client(client_id: str) -> Client:
    """Récupère un client par son ID"""
    for client in _CLIENTS:
        if client.id == client_id:
            return client
    raise ValueError(f"Client {client_id} introuvable")

def get_client_by_telephone(telephone: str) -> Optional[Client]:
    """Récupère un client par téléphone"""
    for client in _CLIENTS:
        if client.telephone == telephone:
            return client
    return None

def lister_clients(
    statut: Optional[StatutClient] = None,
    type_client: Optional[TypeClient] = None
) -> List[Client]:
    """Liste les clients avec filtres optionnels"""
    resultats = _CLIENTS.copy()
    
    if statut:
        resultats = [c for c in resultats if c.statut == statut]
    
    if type_client:
        resultats = [c for c in resultats if c.type_client == type_client]
    
    return resultats

def modifier_client(
    client_id: str,
    nom: Optional[str] = None,
    telephone: Optional[str] = None,
    email: Optional[str] = None,
    adresse: Optional[str] = None
) -> Client:
    """Modifie les infos d'un client"""
    client = get_client(client_id)
    
    if nom:
        client.nom = nom
    if telephone:
        client.telephone = telephone
    if email:
        client.email = email
    if adresse:
        client.adresse = adresse
    
    return client

def changer_statut_client(client_id: str, nouveau_statut: StatutClient) -> Client:
    """Change le statut d'un client"""
    client = get_client(client_id)
    client.statut = nouveau_statut
    return client

def supprimer_client(client_id: str) -> None:
    """Supprime un client"""
    client = get_client(client_id)
    _CLIENTS.remove(client)

def nombre_clients_actifs() -> int:
    """Retourne le nombre de clients actifs"""
    return len([c for c in _CLIENTS if c.statut == StatutClient.ACTIF])

def rechercher_clients(terme: str) -> List[Client]:
    """Recherche clients par nom ou téléphone"""
    terme = terme.lower()
    return [
        c for c in _CLIENTS 
        if terme in c.nom.lower() or terme in c.telephone
    ]
    
    
    