# Relecture attendue de la branche `feature/alerte-transporteurs`

> Version de secours : ce que le second agent doit trouver en démo 2.

## Ce que fait le changement

Il ajoute `alertes_transporteurs()` dans `retards.py` et une section « Alertes transporteurs » dans le rapport. Les tests passent.

## Le problème

`alertes_transporteurs` compte **toutes** les livraisons dans le total, y compris celles encore en cours :

```python
for liv in livraisons:
    total[liv.transporteur] += 1          # compte aussi les livraisons en cours
    if est_en_retard(liv):                # None (en cours) est traité comme "pas en retard"
        retards[liv.transporteur] += 1
```

Or `taux_retard_par_route` les **exclut** (`if statut is None: continue`). Les deux calculs ne suivent pas la même règle.

## Exemple concret tiré des données

| Transporteur | Taux correct (terminées) | Taux de la branche | Alerte attendue | Alerte affichée |
| --- | --- | --- | --- | --- |
| Bon Voyage Cargo | 50 % | 46 % | oui | oui |
| **Trans-Copperbelt** | **33 %** | **25 %** | **oui** | **non** |

Trans-Copperbelt a 4 livraisons en cours sur 16. Elles diluent le taux et l'alerte disparaît.

## Pourquoi les tests ne l'ont pas vu

Le test ajouté n'a aucune livraison en cours.

## Correctif

Prêt à appliquer sur la branche : `git apply demo/secours/correctif_alerte.patch`. Le rapport affiche alors Bon Voyage Cargo à 50 % et Trans-Copperbelt à 33 %.

```python
for liv in livraisons:
    statut = est_en_retard(liv)
    if statut is None:
        continue
    total[liv.transporteur] += 1
    retards[liv.transporteur] += int(statut)
```

Et un test avec une livraison en cours :

```python
def test_alerte_ignore_les_en_cours(self):
    data = [liv("2026-10-01", "2026-10-05", transporteur="T"),
            liv("2026-10-01", "2026-10-01", transporteur="T"),
            liv("2026-10-01", None, transporteur="T")]
    self.assertEqual(alertes_transporteurs(data, seuil=0.4), {"T": 0.5})
```
