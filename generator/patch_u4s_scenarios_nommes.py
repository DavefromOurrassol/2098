#!/usr/bin/env python3
"""
patch_u4s_scenarios_nommes.py — Ourrassol 2098 (2 décembre 2026)
================================================================

Défaut vu au test de la wild card Zéro-R (test-u4) : deux contraintes nommaient un
scénario (« Diffusion massive … dans les mondes coopératifs (new_sustainability) »).
Or une contrainte, comme la description, est imposée dans TOUS les scénarios de
l'hypothèse : la lecture IA de breakdown a parlé de « zones coopératives
(new_sustainability) », l'injection en fortress_world a dû être refaite, et les deux
phrases sont ressorties dans les règles de lore de l'étape ⑤.

generator/hypothese_depuis_texte.py
  1. Consigne à l'IA (✨ Proposer) : une contrainte vaut dans tous les scénarios ; n'y
     nomme jamais un scénario ; un écart passe par delta_level ou polarite par scénario.
  2. Contrôle controle_scenarios_nommes_u4s(h) : un nom de scénario (slug, ou slug écrit
     avec des espaces) dans le nom, la description ou une contrainte -> ERREUR.
  3. Appelé par ✨ Proposer et par Vérifier / Ajouter / Remplacer (verifier_bloc), pour
     tous les types (événement, signal, wild card) : « Ajouter » refuse tant que le bloc
     nomme un scénario. Les hypothèses déjà dans hypotheses.yaml ne sont pas touchées.

generator/et_si_main.py
  4. Règle « fait établi » d'une wild card (U4e) : le nom est mis entre guillemets
     (« Wild card de 2061 : « Zéro-R : … » est un fait établi… » au lieu de deux « : »).

Tout ou rien. Après --apply : rien à relancer (scripts lus à chaque appel ; Flask inchangé).

Usage (depuis la racine du vault) :
    python3 generator/patch_u4s_scenarios_nommes.py           # dry-run
    python3 generator/patch_u4s_scenarios_nommes.py --apply   # écrit (.bak_u4s)
"""

import argparse
import shutil
import sys
from pathlib import Path

TAG = "u4s"

FONCTION_U4S = r'''

# ---------------------------------------------------------------------------
# U4s (2 déc 2026) : un scénario nommé dans le texte imposé de l'hypothèse
# ---------------------------------------------------------------------------

def controle_scenarios_nommes_u4s(h):
    """U4s : erreurs pour chaque nom de scénario cité dans le nom, la description ou une
    contrainte. Ces textes sont imposés dans TOUS les scénarios de l'hypothèse : un
    scénario nommé y fuit dans les autres mondes (lecture IA, injection, règles de lore)."""
    h = h or {}
    contraintes = h.get("contraintes") or []
    if isinstance(contraintes, str):
        contraintes = [contraintes]
    champs = [("nom", h.get("nom")), ("description", h.get("description"))]
    champs += [(f"contrainte {i}", c) for i, c in enumerate(contraintes, 1)]
    msgs = []
    for libelle, texte in champs:
        t = str(texte or "").lower()
        if not t:
            continue
        cites = []
        for s in se.SCENARIOS:
            if "_" in s:   # new_sustainability, ou « new sustainability »
                trouve = (re.search(r"(?<![a-z0-9_])" + re.escape(s) + r"(?![a-z0-9_])", t)
                          or re.search(r"(?<![a-z0-9])" + re.escape(s.replace("_", " ")) + r"(?![a-z0-9])", t))
            else:          # breakdown, reference : aussi des mots anglais -> seulement entre
                           # parenthèses ou après « scénario » / « monde »
                trouve = re.search(r"\(\s*" + s + r"\s*\)|(?:sc[ée]nario|monde)s?\s+(?:de\s+|du\s+)?"
                                   + s + r"(?![a-z0-9])", t)
            if trouve:
                cites.append(s)
        if cites:
            msgs.append(f"{libelle} : nomme le scénario {', '.join(cites)} -- ce texte est imposé dans "
                        f"TOUS les scénarios de l'hypothèse ; retirer le nom (un écart entre scénarios "
                        f"passe par delta_level ou polarite par scénario)")
    return msgs
'''

OPERATIONS = {
    Path("generator/hypothese_depuis_texte.py"): [
        ("1. consigne IA : pas de scénario nommé dans une contrainte",
         "  la lecture des conséquences les traitera comme imposés par l'auteur. Dans le doute, aucune.\n",
         "  la lecture des conséquences les traitera comme imposés par l'auteur. Dans le doute, aucune.\n"
         "  Une contrainte vaut dans TOUS les scénarios de l'hypothèse : n'y nomme jamais un scénario\n"
         "  (ni dans \"nom\" ni dans \"description\") ; un écart entre scénarios passe par \"delta_level\"\n"
         "  ou \"polarite\" par scénario.\n"),
        ("2. fonction controle_scenarios_nommes_u4s()",
         "\n\ndef proposer(texte, _llm=appeler_llm, type_force=None, imposes=None):\n",
         FONCTION_U4S + "\n\ndef proposer(texte, _llm=appeler_llm, type_force=None, imposes=None):\n"),
        ("3a. ✨ Proposer : contrôle U4s",
         "    if wild:   # U4l\n        erreurs += controle_acteurs_propres(h)\n",
         "    if wild:   # U4l\n        erreurs += controle_acteurs_propres(h)\n"
         "    erreurs += controle_scenarios_nommes_u4s(h)   # U4s\n"),
        ("3b. Vérifier / Ajouter / Remplacer : contrôle U4s",
         "    if se.est_wild_card(h):   # U4l\n        err2 += controle_acteurs_propres(h)\n",
         "    if se.est_wild_card(h):   # U4l\n        err2 += controle_acteurs_propres(h)\n"
         "    err2 += controle_scenarios_nommes_u4s(h)   # U4s\n"),
    ],
    Path("generator/et_si_main.py"): [
        ("4. règle « fait établi » : nom entre guillemets",
         '            "message": (f"Wild card de {annee} : {nom} est un fait établi du monde depuis {annee}"\n',
         '            "message": (f"Wild card de {annee} : « {nom} » est un fait établi du monde depuis {annee}"   # U4s\n'),
    ],
}


def main():
    ap = argparse.ArgumentParser(description="Patch U4s : pas de scénario nommé dans le texte imposé.")
    ap.add_argument("--apply", action="store_true", help="écrit les fichiers (sinon dry-run)")
    args = ap.parse_args()
    manquants = [str(f) for f in OPERATIONS if not f.is_file()]
    if manquants:
        sys.exit("✗ introuvable(s) : " + ", ".join(manquants) + " (lancer depuis la racine du vault)")
    if "controle_scenarios_nommes_u4s" in Path("generator/hypothese_depuis_texte.py").read_text(encoding="utf-8"):
        sys.exit("✗ U4s déjà appliqué : rien à faire.")
    a_ecrire, ok = {}, True
    for chemin, ops in OPERATIONS.items():
        texte = chemin.read_text(encoding="utf-8")
        for nom, ancien, neuf in ops:
            n = texte.count(ancien)
            if n != 1:
                print(f"✗ {chemin} : {nom} — ancre trouvée {n} fois (attendu 1)")
                ok = False
                continue
            texte = texte.replace(ancien, neuf)
            print(f"✓ {chemin} : {nom}")
        try:
            compile(texte, str(chemin), "exec")
        except SyntaxError as e:
            print(f"✗ {chemin} ne compile plus : {e}")
            ok = False
        a_ecrire[chemin] = texte
    if not ok:
        sys.exit("✗ Patch non appliqué : aucun fichier n'a été modifié.")
    print("✓ Toutes les ancres trouvées ; les fichiers patchés compilent.")
    if not args.apply:
        print("\n(dry-run) Rien n'est écrit. Relancer avec --apply.")
        return
    for chemin, texte in a_ecrire.items():
        shutil.copy(chemin, chemin.with_name(chemin.name + f".bak_{TAG}"))
        chemin.write_text(texte, encoding="utf-8")
        print(f"→ {chemin} écrit (sauvegarde {chemin.name}.bak_{TAG})")
    print("\nRien à relancer : les scripts sont relus à chaque appel.")


if __name__ == "__main__":
    main()
