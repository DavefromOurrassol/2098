#!/usr/bin/env python3
"""
patch_u4t_ecarts_faibles.py — Ourrassol 2098 (2 décembre 2026)
==============================================================

Vu en réel le 2 déc (rouille du blé, new_sustainability / policy_reform) : l'IA de
✨ Proposer donne une force par scénario (U4o) pour des écarts de 2 à 3 points
(18 / 20), alors que la consigne réserve ce cas aux intensités NETTEMENT différentes.

generator/hypothese_depuis_texte.py
  1. Constante ECART_MIN_PAR_SCENARIO = 3.
  2. Après normalisation des forces par scénario : si l'écart entre la plus forte et la
     plus faible ne dépasse pas 3 points, le dictionnaire est ramené à UN nombre (la plus
     forte valeur), avec un ⚠. Un écart de 4 points ou plus garde le dictionnaire.
     Vaut aussi pour une wild card (sa plus forte valeur reste dans 25-35).

Ne touche que ✨ Proposer (normalisation de la réponse IA) ; un bloc écrit à la main et
passé par Vérifier n'est pas modifié.

Après --apply : rien à relancer.

Usage (depuis la racine du vault) :
    python3 generator/patch_u4t_ecarts_faibles.py           # dry-run
    python3 generator/patch_u4t_ecarts_faibles.py --apply   # écrit (.bak_u4t)
"""

import argparse
import shutil
import sys
from pathlib import Path

TAG = "u4t"
FICHIER = Path("generator/hypothese_depuis_texte.py")

OPERATIONS = [
    ("1. constante ECART_MIN_PAR_SCENARIO",
     "FORCE_MAX = 25\n",
     "FORCE_MAX = 25\n"
     "ECART_MIN_PAR_SCENARIO = 3   # U4t : écart (points) au-dessous duquel une force par scénario devient un nombre\n"),
    ("2. forces par scénario presque égales -> un seul nombre",
     "                force = vals if len(set(vals.values())) > 1 else next(iter(vals.values()))\n",
     "                fort, faible = max(vals.values()), min(vals.values())\n"
     "                if len(vals) > 1 and 0 < fort - faible <= ECART_MIN_PAR_SCENARIO:   # U4t\n"
     "                    av.append(f\"{var} : forces par scénario presque égales ({faible} à {fort}) \"\n"
     "                              f\"-> une seule force, {fort}\")\n"
     "                    force = fort\n"
     "                else:\n"
     "                    force = vals if len(set(vals.values())) > 1 else next(iter(vals.values()))\n"),
]


def main():
    ap = argparse.ArgumentParser(description="Patch U4t : écarts faibles entre scénarios -> une force.")
    ap.add_argument("--apply", action="store_true", help="écrit le fichier (sinon dry-run)")
    args = ap.parse_args()
    if not FICHIER.is_file():
        sys.exit(f"✗ introuvable : {FICHIER} (lancer depuis la racine du vault)")
    texte = FICHIER.read_text(encoding="utf-8")
    if "ECART_MIN_PAR_SCENARIO" in texte:
        sys.exit("✗ U4t déjà appliqué : rien à faire.")
    ok = True
    for nom, ancien, neuf in OPERATIONS:
        n = texte.count(ancien)
        if n != 1:
            print(f"✗ {FICHIER} : {nom} — ancre trouvée {n} fois (attendu 1)")
            ok = False
            continue
        texte = texte.replace(ancien, neuf)
        print(f"✓ {FICHIER} : {nom}")
    try:
        compile(texte, str(FICHIER), "exec")
    except SyntaxError as e:
        print(f"✗ {FICHIER} ne compile plus : {e}")
        ok = False
    if not ok:
        sys.exit("✗ Patch non appliqué : le fichier n'a pas été modifié.")
    print("✓ Toutes les ancres trouvées ; le fichier patché compile.")
    if not args.apply:
        print("\n(dry-run) Rien n'est écrit. Relancer avec --apply.")
        return
    shutil.copy(FICHIER, FICHIER.with_name(FICHIER.name + f".bak_{TAG}"))
    FICHIER.write_text(texte, encoding="utf-8")
    print(f"→ {FICHIER} écrit (sauvegarde {FICHIER.name}.bak_{TAG})")
    print("\nRien à relancer : le script est relu à chaque appel.")


if __name__ == "__main__":
    main()
