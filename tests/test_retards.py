"""Tests : python -m unittest discover tests"""

import unittest
from datetime import date

from livraisons.chargement import Livraison
from livraisons.retards import alertes_transporteurs, retard_jours, taux_retard_par_route


def liv(prevue, reelle, transporteur="T1", origine="A", destination="B"):
    return Livraison("X", transporteur, origine, destination, 10, 100,
                     date.fromisoformat(prevue),
                     date.fromisoformat(reelle) if reelle else None)


class TestRetards(unittest.TestCase):
    def test_retard_positif(self):
        self.assertEqual(retard_jours(liv("2026-10-01", "2026-10-03")), 2)

    def test_avance_compte_comme_zero(self):
        self.assertEqual(retard_jours(liv("2026-10-03", "2026-10-01")), 0)

    def test_en_cours_inconnu(self):
        self.assertIsNone(retard_jours(liv("2026-10-01", None)))

    def test_taux_ignore_les_en_cours(self):
        data = [liv("2026-10-01", "2026-10-02"), liv("2026-10-01", "2026-10-01"),
                liv("2026-10-01", None)]
        self.assertEqual(taux_retard_par_route(data), {"A -> B": 0.5})

    def test_alerte_transporteur(self):
        data = [liv("2026-10-01", "2026-10-05", transporteur="Lent"),
                liv("2026-10-01", "2026-10-01", transporteur="Rapide")]
        self.assertEqual(alertes_transporteurs(data), {"Lent": 1.0})


if __name__ == "__main__":
    unittest.main()
