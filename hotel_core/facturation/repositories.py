# apps/facturation/repositories.py
from typing import List, Optional
from decimal import Decimal
from django.core.exceptions import ObjectDoesNotExist

from hotel_core.facturation import (
    Facture as CoreFacture, LigneFacture, Paiement,
    TypeFacture, StatutFacture, ModePaiement, TypeTVA
)
from .models import FactureModel


class FactureRepository:
    """Repository pour les factures"""

    def _to_core_ligne(self, ligne_dict: dict) -> LigneFacture:
        return LigneFacture(
            id=ligne_dict['id'],
            description=ligne_dict['description'],
            quantite=Decimal(str(ligne_dict['quantite'])),
            prix_unitaire=Decimal(str(ligne_dict['prix_unitaire'])),
            tva=TypeTVA(ligne_dict['tva']),
            remise=Decimal(str(ligne_dict.get('remise', 0)))
        )

    def _to_core_paiement(self, paiement_dict: dict) -> Paiement:
        from datetime import datetime
        return Paiement(
            id=paiement_dict['id'],
            facture_id=paiement_dict['facture_id'],
            montant=Decimal(str(paiement_dict['montant'])),
            mode=ModePaiement(paiement_dict['mode']),
            date_paiement=datetime.fromisoformat(paiement_dict['date_paiement']) if isinstance(paiement_dict['date_paiement'], str) else paiement_dict['date_paiement'],
            reference=paiement_dict.get('reference'),
            notes=paiement_dict.get('notes')
        )

    def to_core(self, model: FactureModel) -> CoreFacture:
        lignes = [self._to_core_ligne(l) for l in model.lignes]
        paiements = [self._to_core_paiement(p) for p in model.paiements] if model.paiements else []
        
        return CoreFacture(
            id=model.id,
            numero=model.numero,
            client_id=model.client_id,
            type_facture=TypeFacture(model.type_facture),
            date_emission=model.date_emission,
            date_echeance=model.date_echeance,
            lignes=lignes,
            paiements=paiements,
            statut=StatutFacture(model.statut),
            notes=model.notes,
            reference_reservation=model.reference_reservation
        )

    def to_model(self, core: CoreFacture) -> FactureModel:
        lignes_json = [
            {
                'id': l.id,
                'description': l.description,
                'quantite': float(l.quantite),
                'prix_unitaire': float(l.prix_unitaire),
                'tva': l.tva.value,
                'remise': float(l.remise)
            }
            for l in core.lignes
        ]
        
        paiements_json = [
            {
                'id': p.id,
                'facture_id': p.facture_id,
                'montant': float(p.montant),
                'mode': p.mode.value,
                'date_paiement': p.date_paiement.isoformat(),
                'reference': p.reference,
                'notes': p.notes
            }
            for p in core.paiements
        ] if core.paiements else []
        
        model, _ = FactureModel.objects.update_or_create(
            id=core.id,
            defaults={
                'numero': core.numero,
                'client_id': core.client_id,
                'type_facture': core.type_facture.value,
                'date_emission': core.date_emission,
                'date_echeance': core.date_echeance,
                'statut': core.statut.value,
                'lignes': lignes_json,
                'paiements': paiements_json,
                'notes': core.notes,
                'reference_reservation': core.reference_reservation
            }
        )
        return model

    def save(self, core: CoreFacture) -> CoreFacture:
        self.to_model(core)
        return core

    def get(self, facture_id: str) -> Optional[CoreFacture]:
        try:
            model = FactureModel.objects.get(id=facture_id)
            return self.to_core(model)
        except ObjectDoesNotExist:
            return None

    def get_by_numero(self, numero: str) -> Optional[CoreFacture]:
        try:
            model = FactureModel.objects.get(numero=numero)
            return self.to_core(model)
        except ObjectDoesNotExist:
            return None

    def get_all(self) -> List[CoreFacture]:
        return [self.to_core(m) for m in FactureModel.objects.all()]

    def get_by_client(self, client_id: str) -> List[CoreFacture]:
        return [self.to_core(m) for m in FactureModel.objects.filter(client_id=client_id)]

    def get_by_statut(self, statut: StatutFacture) -> List[CoreFacture]:
        return [self.to_core(m) for m in FactureModel.objects.filter(statut=statut.value)]

    def delete(self, facture_id: str) -> bool:
        try:
            FactureModel.objects.get(id=facture_id).delete()
            return True
        except ObjectDoesNotExist:
            return False
        
        
        