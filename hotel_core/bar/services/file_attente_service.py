# hotel_core/bar/services/file_attente_service.py
"""
Service pour la file d'attente du bar
"""

from typing import List, Optional, Dict
from datetime import datetime
from ..modele import FileAttenteBar

_FILE_ATTENTE: Dict[str, FileAttenteBar] = {}
_compteur_file = 0


def _generer_id_file() -> str:
    global _compteur_file
    _compteur_file += 1
    return f"FILE-BAR-{_compteur_file:04d}"


def ajouter_file_attente_bar(nombre_personnes: int, nom_client: str = None, telephone: str = None) -> FileAttenteBar:
    """Ajoute un client dans la file d'attente"""
    file = FileAttenteBar(
        id=_generer_id_file(),
        nombre_personnes=nombre_personnes,
        nom_client=nom_client,
        telephone=telephone
    )
    _FILE_ATTENTE[file.id] = file
    return file


def get_file_attente_bar() -> List[FileAttenteBar]:
    """Liste la file d'attente"""
    files = list(_FILE_ATTENTE.values())
    return [f for f in files if f.statut == "EN_ATTENTE"]


def placer_client_bar(file_id: str, table_numero: str) -> FileAttenteBar:
    """Place un client de la file d'attente à une table"""
    file = _FILE_ATTENTE.get(file_id)
    if not file:
        raise ValueError(f"File {file_id} introuvable")
    
    from .table_service import get_table_bar
    table = get_table_bar(table_numero)
    if not table:
        raise ValueError(f"Table {table_numero} introuvable")
    
    if table.capacite < file.nombre_personnes:
        raise ValueError(f"Table {table_numero} trop petite ({table.capacite} places max)")
    
    file.statut = "PLACE"
    file.table_assigned = table_numero
    
    return file


def get_file_attente_count() -> int:
    """Retourne le nombre de clients en attente"""
    return len(get_file_attente_bar())


def retirer_client_file(file_id: str) -> bool:
    """Retire un client de la file d'attente"""
    if file_id in _FILE_ATTENTE:
        del _FILE_ATTENTE[file_id]
        return True
    return False

