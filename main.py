"""Point d'entrée : python main.py"""

import sys
from pathlib import Path

from livraisons.chargement import charger_livraisons
from livraisons.rapport import rapport_texte

DONNEES = Path(__file__).parent / "data" / "livraisons.csv"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # accents corrects même quand la sortie est redirigée (agent, pipe)
    print(rapport_texte(charger_livraisons(DONNEES)))
