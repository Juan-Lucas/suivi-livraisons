"""Mise en forme du rapport affiché dans le terminal."""

from .chargement import Livraison
from .retards import alertes_transporteurs, retard_moyen, taux_retard_par_route


def rapport_texte(livraisons: list[Livraison]) -> str:
    terminees = [l for l in livraisons if l.est_terminee]
    lignes = [
        "=== Suivi des livraisons ===",
        f"Livraisons : {len(livraisons)} ({len(terminees)} terminées, "
        f"{len(livraisons) - len(terminees)} en cours)",
        f"Retard moyen : {retard_moyen(livraisons):.1f} jour(s)",
        "",
        "Taux de retard par route :",
    ]
    taux = taux_retard_par_route(livraisons)
    for route, t in sorted(taux.items(), key=lambda x: -x[1]):
        lignes.append(f"  {route:<28} {t:>5.0%}")
    alertes = alertes_transporteurs(livraisons)
    lignes += ["", "Alertes transporteurs (taux de retard > 30 %) :"]
    if not alertes:
        lignes.append("  aucune")
    for transporteur, t in sorted(alertes.items(), key=lambda x: -x[1]):
        lignes.append(f"  ! {transporteur:<26} {t:>5.0%}")
    return "\n".join(lignes)
