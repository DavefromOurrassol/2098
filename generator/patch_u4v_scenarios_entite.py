#!/usr/bin/env python3
"""patch_u4v_scenarios_entite.py — U4v (13 déc 2026)

Constat (test A1 bloc 1, « Musée des Souverainetés Territoriales de Genève-Bunker ») :
l'hypothèse d'entité limitée à fortress_world a reçu des instances dans les 6 scénarios.
Cause : l'ajout écrit une liste d'un seul scénario sous forme de chaîne
(`scenarios: fortress_world`) ; entree_entite() n'acceptait qu'une liste, donc aucun
scenario_hint n'était transmis, et create_entities_and_instances.py prenait les 6 scénarios.

Correctif dans generator/et_si_dossiers.py, entree_entite() : `scenarios` donné en chaîne
(un scénario, ou plusieurs séparés par des virgules ou des espaces) est lu comme une liste ;
« tous » (ou vide) garde le comportement actuel (6 scénarios).

Usage, depuis la racine du vault :
  python3 generator/patch_u4v_scenarios_entite.py           # dry-run
  python3 generator/patch_u4v_scenarios_entite.py --apply   # écrit (.bak_u4v)
"""
import shutil
import subprocess
import sys
from pathlib import Path

CIBLE = Path("generator/et_si_dossiers.py")

AVANT = '''    scen = brut.get("scenarios")
    if isinstance(scen, list) and scen:
        idee["scenario_hint"] = [str(s) for s in scen]
    return idee
'''
APRES = '''    scen = brut.get("scenarios")
    if isinstance(scen, str):   # U4v : une liste d'un seul scénario est écrite en chaîne
        scen = ([] if scen.strip().lower() in ("", "tous", "all")
                else [s for s in re.split(r"[,\\s]+", scen.strip()) if s])
    if isinstance(scen, list) and scen:
        idee["scenario_hint"] = [str(s) for s in scen]
    return idee
'''

TEST = ("import sys; sys.path.insert(0, 'generator'); import et_si_dossiers as d; "
        "b = {'id': 'x', 'nom': 'X', 'categorie': 'institution', 'scenario_ref': 'fortress_world'}; "
        "assert d.entree_entite(dict(b, scenarios='fortress_world'))['scenario_hint'] == ['fortress_world']; "
        "assert d.entree_entite(dict(b, scenarios='breakdown, reference'))['scenario_hint'] == ['breakdown', 'reference']; "
        "assert d.entree_entite(dict(b, scenarios=['reference']))['scenario_hint'] == ['reference']; "
        "assert 'scenario_hint' not in d.entree_entite(dict(b, scenarios='tous')); "
        "print('  ✓ import et 4 tests de entree_entite')")


def main():
    apply = "--apply" in sys.argv
    if not CIBLE.exists():
        sys.exit(f"✗ {CIBLE} introuvable : lancer depuis la racine du vault")
    texte = CIBLE.read_text(encoding="utf-8")
    if "# U4v" in texte:
        sys.exit(f"✓ {CIBLE} déjà patché (U4v) : rien à faire")
    n = texte.count(AVANT)
    if n != 1:
        sys.exit(f"✗ ancre trouvée {n} fois (attendu 1) — rien n'est écrit")
    print("  ✓ ancre repérée")
    nouveau = texte.replace(AVANT, APRES)
    try:
        compile(nouveau, str(CIBLE), "exec")
    except SyntaxError as e:
        sys.exit(f"✗ syntaxe invalide après patch : {e} — rien n'est écrit")
    print("  ✓ syntaxe correcte")
    if not apply:
        print(f"\nDRY-RUN : {CIBLE} non modifié. Relancer avec --apply.")
        return
    bak = CIBLE.with_name(CIBLE.name + ".bak_u4v")
    shutil.copy2(CIBLE, bak)
    CIBLE.write_text(nouveau, encoding="utf-8")
    print(f"\n✓ {CIBLE} écrit (sauvegarde {bak.name})")
    r = subprocess.run([sys.executable, "-c", TEST], capture_output=True, text=True)
    print(r.stdout.strip() or ("✗ test : " + r.stderr.strip()[-400:]))


if __name__ == "__main__":
    main()
