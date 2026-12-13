#!/usr/bin/env python3
"""patch_u4u_instance_imbriquee.py — U4u (2 déc 2026)

Constat (test A1 bloc 1, « Collectif Mnémosyne — Nœud de Genève ») : l'IA a répondu deux fois
(≈ 1 500 tokens), JSON lu sans erreur, mais nom, rôle, description et impacts tous vides.
Cause la plus probable : l'instance était imbriquée sous une clé (ex. {"instance": {...}}).
Le retry signes_distinctifs, déclenché pour rien, a eu le même défaut.

Correctif dans generator/instance_generation_common.py :
  1. deballer_instance() : si la racine n'a pas les champs d'une instance, cherche le
     sous-objet qui les porte (3 niveaux au plus) et l'utilise ; ⚠ affiché ;
  2. appliqué à la réponse principale ET à la relance signes_distinctifs ;
  3. si, malgré cela, aucun champ attendu n'est présent : la réponse lue est sauvée dans
     gui/logs/llm_json_echec_*.txt (diagnostic), avec la liste de ses clés.

Usage, depuis la racine du vault :
  python3 generator/patch_u4u_instance_imbriquee.py           # dry-run
  python3 generator/patch_u4u_instance_imbriquee.py --apply   # écrit (.bak_u4u)
"""
import shutil
import subprocess
import sys
from pathlib import Path

CIBLE = Path("generator/instance_generation_common.py")
TAG = "U4u"

FONCTION = '''

# U4u (2 déc 2026) : instance imbriquée sous une clé ({"instance": {...}})
CHAMPS_INSTANCE_U4U = ("nom", "role_dans_scenario", "description_journalistique",
                       "impact_local", "impact_systemique_global", "trajectoire")


def deballer_instance(data):
    """Si la racine de la réponse n'a pas les champs d'une instance, cherche (3 niveaux au
    plus) le sous-objet qui en porte le plus et le renvoie, complété des autres clés de la
    racine. Retourne (données, chemin) ; chemin = None si rien n'a été changé."""
    if not isinstance(data, dict):
        return data, None

    def score(d):
        return sum(1 for k in CHAMPS_INSTANCE_U4U if k in d)

    if score(data) >= 2:
        return data, None
    meilleur, chemin, best = None, None, 1
    pile = [(data, [])]
    while pile:
        d, ch = pile.pop()
        if len(ch) >= 3:
            continue
        for k, v in d.items():
            enfants = ([(v, ch + [str(k)])] if isinstance(v, dict) else
                       [(it, ch + [f"{k}[{i}]"]) for i, it in enumerate(v)
                        if isinstance(it, dict)] if isinstance(v, list) else [])
            for sous, ch2 in enfants:
                s = score(sous)
                if s > best:
                    meilleur, chemin, best = sous, ch2, s
                pile.append((sous, ch2))
    if meilleur is None:
        return data, None
    resultat = dict(meilleur)
    tete = chemin[0].split("[")[0]
    for k, v in data.items():
        if k != tete and k not in resultat:
            resultat[k] = v
    return resultat, " > ".join(chemin)
'''

REMPLACEMENTS = [
    # 1. la fonction, après _sauver_reponse_brute
    ('        return f"(non sauvegardée : {e})"\n',
     '        return f"(non sauvegardée : {e})"\n' + FONCTION),
    # 2. réponse principale
    ('    retry_signes = False\n'
     '    if not (instance_data.get("signes_distinctifs") or "").strip():\n',
     '    instance_data, _chemin_u4u = deballer_instance(instance_data)   # U4u\n'
     '    if _chemin_u4u:\n'
     '        print(f"\\n     ⚠ réponse IA imbriquée sous « {_chemin_u4u} » : "\n'
     '              f"instance extraite (U4u)", end="")\n'
     '    retry_signes = False\n'
     '    if not (instance_data.get("signes_distinctifs") or "").strip():\n'),
    # 3. relance signes_distinctifs
    ('            instance_data_retry = _retry_with_signes_distinctifs_feedback(client, prompt)\n',
     '            instance_data_retry = _retry_with_signes_distinctifs_feedback(client, prompt)\n'
     '            instance_data_retry, _ = deballer_instance(instance_data_retry)   # U4u\n'),
    # 4. diagnostic si aucun champ attendu
    ('    if issues:\n'
     '        print("✗")\n'
     '        for i in issues:\n'
     '            print(f"     - {i}")\n'
     '        return {"status": "needs_review", "issues": issues, "instance_data": instance_data}\n',
     '    if issues:\n'
     '        print("✗")\n'
     '        if not any(instance_data.get(c) for c in\n'
     '                   ("nom", "role_dans_scenario", "description_journalistique")):   # U4u\n'
     '            _f_u4u = _sauver_reponse_brute(json.dumps(instance_data, ensure_ascii=False,\n'
     '                                                      indent=2, default=str))\n'
     '            print(f"     (réponse IA lue sans aucun champ attendu ; clés : "\n'
     '                  f"{sorted(map(str, instance_data))[:15]} ; sauvée dans {_f_u4u})")\n'
     '        for i in issues:\n'
     '            print(f"     - {i}")\n'
     '        return {"status": "needs_review", "issues": issues, "instance_data": instance_data}\n'),
]


def main():
    apply = "--apply" in sys.argv
    if not CIBLE.exists():
        sys.exit(f"✗ {CIBLE} introuvable : lancer depuis la racine du vault")
    texte = CIBLE.read_text(encoding="utf-8")
    if "deballer_instance" in texte:
        sys.exit(f"✓ {CIBLE} déjà patché ({TAG}) : rien à faire")
    nouveau = texte
    for i, (avant, apres) in enumerate(REMPLACEMENTS, 1):
        n = nouveau.count(avant)
        if n != 1:
            sys.exit(f"✗ point {i} : ancre trouvée {n} fois (attendu 1) — rien n'est écrit")
        nouveau = nouveau.replace(avant, apres)
        print(f"  ✓ point {i} repéré")
    try:
        compile(nouveau, str(CIBLE), "exec")
    except SyntaxError as e:
        sys.exit(f"✗ syntaxe invalide après patch : {e} — rien n'est écrit")
    print("  ✓ syntaxe correcte")
    if not apply:
        print(f"\nDRY-RUN : {CIBLE} non modifié. Relancer avec --apply.")
        return
    bak = CIBLE.with_name(CIBLE.name + ".bak_u4u")
    shutil.copy2(CIBLE, bak)
    CIBLE.write_text(nouveau, encoding="utf-8")
    print(f"\n✓ {CIBLE} écrit (sauvegarde {bak.name})")
    r = subprocess.run([sys.executable, "-c",
                        "import sys; sys.path.insert(0, 'generator'); "
                        "import instance_generation_common as m; "
                        "d, c = m.deballer_instance({'instance': {'nom': 'X', "
                        "'role_dans_scenario': 'r'}, 'propagation_via_matrice': True}); "
                        "assert d['nom'] == 'X' and d['propagation_via_matrice'] and c == 'instance'; "
                        "print('  ✓ import et test de deballer_instance')"],
                       capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip()[-400:])


if __name__ == "__main__":
    main()
