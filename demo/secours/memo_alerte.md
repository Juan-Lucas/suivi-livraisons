# Mémo — Alerte par transporteur

> Version de secours : à montrer si l'agent ne répond pas pendant la démo.

## Ce que fait la fonctionnalité

Le rapport signale chaque transporteur dont le taux de retard dépasse 30 %.
Le taux est calculé sur les livraisons **terminées** uniquement.
Le seuil est réglable.

## Fichiers touchés

| Fichier | Changement |
| --- | --- |
| `livraisons/retards.py` | Nouvelle fonction `alertes_transporteurs(livraisons, seuil)` |
| `livraisons/rapport.py` | Nouvelle section « Alertes transporteurs » dans le rapport |
| `tests/test_retards.py` | Tests de la nouvelle fonction |

## Options d'implémentation

**Option A — Fonction dédiée, calquée sur `taux_retard_par_route`**

- Avantage : simple, lisible, cohérent avec le code existant.
- Inconvénient : duplication de la logique de comptage.

**Option B — Fonction générique `taux_retard_par(cle)`**

On factorise : `taux_retard_par(livraisons, cle=lambda l: l.route)` puis `cle=lambda l: l.transporteur`.

- Avantage : une seule logique de comptage, donc une seule règle pour les livraisons en cours.
- Inconvénient : un peu plus abstrait pour un débutant.

## Cas limites

- **Livraisons en cours** (`date_reelle` vide) : on ne sait pas encore si elles seront en retard. Elles doivent être **exclues** du total, comme dans `taux_retard_par_route`. Les compter fausserait le taux à la baisse.
- Transporteur sans aucune livraison terminée : pas de taux, donc pas d'alerte (éviter la division par zéro).
- Taux exactement égal au seuil : décider si c'est `>` ou `>=`.

## Décisions

- Option retenue : …
- Raison : …
- Seuil égal à 30 % : alerte ou pas ? …
