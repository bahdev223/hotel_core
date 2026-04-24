# hotel_core/bar/services/table_service.py
from typing import List, Optional, Dict
from datetime import datetime
from ..modele import TableBar, StatutTableBar

_TABLES: Dict[str, TableBar] = {}


def ajouter_table_bar(numero: str, capacite: int, zone: str = None) -> TableBar:
    if numero in _TABLES:
        raise ValueError(f"Table {numero} existe déjà")
    table = TableBar(numero=numero, capacite=capacite, zone=zone)
    _TABLES[numero] = table
    return table


def get_table_bar(numero: str) -> Optional[TableBar]:
    return _TABLES.get(numero)


def lister_tables_bar(statut: Optional[StatutTableBar] = None, zone: Optional[str] = None) -> List[TableBar]:
    tables = list(_TABLES.values())
    if statut:
        tables = [t for t in tables if t.statut == statut]
    if zone:
        tables = [t for t in tables if t.zone == zone]
    return sorted(tables, key=lambda x: x.numero)


def tables_libres_bar() -> List[TableBar]:
    return [t for t in _TABLES.values() if t.statut == StatutTableBar.LIBRE]


def tables_occupees_bar() -> List[TableBar]:
    return [t for t in _TABLES.values() if t.statut == StatutTableBar.OCCUPEE]


def changer_statut_table_bar(numero: str, nouveau_statut: StatutTableBar) -> TableBar:
    table = get_table_bar(numero)
    if not table:
        raise ValueError(f"Table {numero} introuvable")
    table.statut = nouveau_statut
    return table


def assigner_serveur_bar(table_numero: str, serveur_id: str) -> TableBar:
    table = get_table_bar(table_numero)
    if not table:
        raise ValueError(f"Table {table_numero} introuvable")
    table.serveur_id = serveur_id
    return table


def liberer_table_bar(table_numero: str) -> TableBar:
    table = get_table_bar(table_numero)
    if not table:
        raise ValueError(f"Table {table_numero} introuvable")
    table.statut = StatutTableBar.LIBRE
    table.commande_id = None
    table.serveur_id = None
    table.heure_arrivee = None
    return table



