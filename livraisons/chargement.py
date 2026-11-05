"""Chargement des livraisons depuis un fichier CSV."""

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Optional


@dataclass
class Livraison:
    id: str
    transporteur: str
    origine: str
    destination: str
    distance_km: int
    poids_kg: int
    date_prevue: date
    date_reelle: Optional[date]  # None = livraison encore en cours

    @property
    def est_terminee(self) -> bool:
        return self.date_reelle is not None

    @property
    def route(self) -> str:
        return f"{self.origine} -> {self.destination}"


def _lire_date(texte: str) -> Optional[date]:
    texte = texte.strip()
    return date.fromisoformat(texte) if texte else None


def charger_livraisons(chemin: str | Path) -> list[Livraison]:
    """Lit le CSV et renvoie une liste de Livraison."""
    livraisons = []
    with open(chemin, newline="", encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            livraisons.append(
                Livraison(
                    id=ligne["id"],
                    transporteur=ligne["transporteur"],
                    origine=ligne["origine"],
                    destination=ligne["destination"],
                    distance_km=int(ligne["distance_km"]),
                    poids_kg=int(ligne["poids_kg"]),
                    date_prevue=_lire_date(ligne["date_prevue"]),
                    date_reelle=_lire_date(ligne["date_reelle"]),
                )
            )
    return livraisons
