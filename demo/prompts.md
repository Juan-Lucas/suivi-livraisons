# Prompts de la démo

Les trois prompts à taper en direct. Ils fonctionnent avec Claude Code, Gemini CLI ou tout agent qui lit le dossier du projet.
Lance l'agent depuis la racine `suivi-livraisons/`.

---

## Démo 1 — Le mémo avant de coder (branche `main`)

```
Je veux ajouter une alerte par transporteur : signaler les transporteurs
dont le taux de retard dépasse 30 %.

Avant d'écrire la moindre ligne de code, rédige un mémo dans
demo/memo_alerte.md avec :
1. ce que la fonctionnalité doit faire, en 3 lignes ;
2. les fichiers qui seront touchés et pourquoi ;
3. au moins deux options d'implémentation, avec avantages et inconvénients ;
4. les cas limites à traiter (pense aux livraisons encore en cours) ;
5. une section « Décisions » vide que je remplirai.

N'implémente rien.
```

Pendant la démo : lis le mémo à voix haute, choisis une option, écris ta décision et ta raison dans la section « Décisions ».

Message à faire passer : *le mémo m'oblige à comprendre avant que le code existe.*

---

## Démo 2 — La relecture par un second agent (nouvelle session)

La branche `feature/alerte-transporteurs` est préparée à l'avance, avec un défaut volontaire. Dis-le à la salle après la révélation (voir le guide de démo).

Ouvre une **nouvelle** session de l'agent (sans l'historique de la démo 1), puis :

```
Un collègue a écrit la branche feature/alerte-transporteurs.
Lis le diff avec : git diff main..feature/alerte-transporteurs

Ne te contente pas de valider. Explique-moi :
1. ce que fait le changement, en langage simple ;
2. s'il est cohérent avec la façon dont le reste du code calcule les retards
   (compare avec taux_retard_par_route) ;
3. un exemple concret, tiré de data/livraisons.csv, où le résultat serait faux.
```

Résultat attendu : l'agent remarque que `alertes_transporteurs` compte les livraisons **en cours** dans le total, alors que `taux_retard_par_route` les exclut. Trans-Copperbelt tombe à 25 % au lieu de 33 % et l'alerte disparaît. Les tests passent quand même.

Puis corrige toi-même, **sans l'agent**. Dans `livraisons/retards.py`, fonction `alertes_transporteurs`, remplace les trois lignes de la boucle par :

```python
        statut = est_en_retard(liv)
        if statut is None:
            continue
        total[liv.transporteur] += 1
        retards[liv.transporteur] += int(statut)
```

Relance `python main.py` : Trans-Copperbelt revient à 33 % et Bon Voyage Cargo remonte à 50 %.
Faute de frappe ? `git restore .` puis `git apply demo/secours/correctif_alerte.patch`.

Message à faire passer : *les tests sont verts, le code est propre, et pourtant c'est faux. L'agent trouve le défaut ; je le corrige, parce que je sais pourquoi la correction marche.*

---

## Démo 3 — L'explication visuelle d'un module précis

```
Crée une page HTML autonome, demo/explication_retards.html, qui explique
le module livraisons/retards.py à quelqu'un qui découvre le projet.

- Un schéma du chemin d'une livraison : CSV -> Livraison -> retard_jours
  -> est_en_retard -> taux par route.
- Un exemple chiffré avec 3 vraies livraisons de data/livraisons.csv, sur la
  route Kasumbalesa -> Lubumbashi (une en retard, une à l'heure, une en cours),
  puis le taux de cette route : il doit être le même que dans python main.py.
- Le moins de texte possible : des visuels d'abord.
- Seulement ce module, pas tout le projet.
```

Ouvre la page dans le navigateur et parcours-la.

Message à faire passer : *une fonctionnalité précise à la fois. Demander « explique tout le projet » donne un résultat vague.*
