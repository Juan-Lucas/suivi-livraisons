# suivi-livraisons — projet de démo DevFest Lubumbashi 2026

Petit projet Python pour le talk « Coder avec des agents IA sans perdre la compréhension ».
Il calcule les retards de livraison sur des routes du Haut-Katanga et du Lualaba.

Les données (`data/livraisons.csv`, 60 livraisons) sont **fictives**, tout comme les noms de transporteurs.

## Lancer

Python 3.10 ou plus, aucune dépendance.

```
python main.py                          # affiche le rapport
python -m unittest discover tests       # lance les tests
```

## Structure

```
data/livraisons.csv        données fictives
livraisons/chargement.py   lecture du CSV -> objets Livraison
livraisons/retards.py      retard en jours, taux de retard par route
livraisons/rapport.py      rapport texte
tests/                     tests unitaires
demo/prompts.md            les 3 prompts de la démo
demo/secours/              résultats préparés si l'agent ou internet lâche
```

## Les deux branches

| Branche | Contenu |
| --- | --- |
| `main` | Point de départ de la démo 1 |
| `feature/alerte-transporteurs` | La modification à relire en démo 2 (contient un défaut volontaire) |

Voir le défaut : `git checkout feature/alerte-transporteurs` puis `python main.py`. Trans-Copperbelt n'apparaît pas dans les alertes alors qu'il devrait (33 %). Explication dans `demo/secours/revue_attendue.md`.

Corriger le défaut (sur la branche) : `git apply demo/secours/correctif_alerte.patch`, puis `python main.py`. Annuler : `git restore .`.

Revenir au départ : `git checkout main`.
