"""Calcul des retards de livraison."""

from collections import defaultdict

from .chargement import Livraison

TOLERANCE_JOURS = 0  # une livraison est en retard si elle arrive après la date prévue


def retard_jours(liv: Livraison) -> int | None:
    """Nombre de jours de retard (0 si à l'heure ou en avance).

    Renvoie None pour une livraison encore en cours : on ne peut pas encore savoir.
    """
    if not liv.est_terminee:
        return None
    return max(0, (liv.date_reelle - liv.date_prevue).days)


def est_en_retard(liv: Livraison) -> bool | None:
    r = retard_jours(liv)
    if r is None:
        return None
    return r > TOLERANCE_JOURS


def taux_retard_par_route(livraisons: list[Livraison]) -> dict[str, float]:
    """Part des livraisons terminées arrivées en retard, pour chaque route.

    Les livraisons en cours sont exclues du calcul.
    """
    total = defaultdict(int)
    retards = defaultdict(int)
    for liv in livraisons:
        statut = est_en_retard(liv)
        if statut is None:
            continue
        total[liv.route] += 1
        retards[liv.route] += int(statut)
    return {route: retards[route] / total[route] for route in total}


SEUIL_ALERTE = 0.30  # alerte si plus de 30 % de livraisons en retard


def alertes_transporteurs(livraisons: list[Livraison],
                          seuil: float = SEUIL_ALERTE) -> dict[str, float]:
    """Transporteurs dont le taux de retard dépasse le seuil."""
    total = defaultdict(int)
    retards = defaultdict(int)
    for liv in livraisons:
        total[liv.transporteur] += 1
        if est_en_retard(liv):
            retards[liv.transporteur] += 1
    taux = {t: retards[t] / total[t] for t in total}
    return {t: v for t, v in taux.items() if v > seuil}


def retard_moyen(livraisons: list[Livraison]) -> float:
    """Retard moyen en jours, sur les livraisons terminées."""
    valeurs = [r for r in (retard_jours(l) for l in livraisons) if r is not None]
    return sum(valeurs) / len(valeurs) if valeurs else 0.0
