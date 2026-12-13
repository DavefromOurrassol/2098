#!/usr/bin/env python3
"""Cherche des articles candidats pour A1 bloc 1 (Articles -> « et si ? »).

Lecture seule. Critères : nom de fichier AAAAMMJJ_HHMMSS_*.md, en-tête avec une
clé `titre`, scénario autre que new_sustainability. Pour chaque article :
- annees_seules : « en 2043 » sans mois devant (indice pour U4p « mois inconnu ») ;
- incises : passages entre tirets ou parenthèses (indice pour U4m) ;
- kharg : l'article parle de Kharg-9 (déjà vu pour U4m, à éviter).

Usage, depuis la racine du vault :
  python3 generator/cherche_article_test.py [--par-scenario 5]
"""
import argparse
import re
from pathlib import Path

import yaml

SCENARIOS = ["breakdown", "fortress_world", "new_sustainability",
             "eco_communalism", "policy_reform", "reference"]
RE_NOM = re.compile(r"^\d{8}_\d{6}_.*\.md$")
RE_ANNEE = re.compile(r"(?<![\w])(en|dès|depuis|de) (20[2-9]\d)\b", re.I)
RE_INCISE = re.compile(r"\s[—–]\s[^—–\n]{10,200}?\s[—–]\s|\([^()\n]{15,200}\)")
EXCLUS = {".git", "_backups", "_a_supprimer", "Old", "node_modules", "site"}


def lire_entete(texte):
    if not texte.startswith("---"):
        return None, texte
    fin = texte.find("\n---", 3)
    if fin < 0:
        return None, texte
    try:
        meta = yaml.safe_load(texte[3:fin]) or {}
    except yaml.YAMLError:
        return None, texte
    return (meta if isinstance(meta, dict) else None), texte[fin + 4:]


def scenario_de(meta, chemin):
    sc = meta.get("scenario")
    if isinstance(sc, str) and sc in SCENARIOS:
        return sc
    for s in SCENARIOS:
        if s in chemin.parts or s in chemin.name:
            return s
    return "?"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--par-scenario", type=int, default=5)
    args = ap.parse_args()

    racine = Path(".")
    trouves = {}
    total = 0
    diag_noms, diag_dossiers, diag_cles, diag_sans_entete = 0, {}, {}, 0
    for p in racine.rglob("*.md"):
        if any(part in EXCLUS for part in p.parts) or not RE_NOM.match(p.name):
            continue
        try:
            texte = p.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        meta, corps = lire_entete(texte)
        diag_noms += 1
        d = str(p.parent)
        diag_dossiers[d] = diag_dossiers.get(d, 0) + 1
        if not meta:
            diag_sans_entete += 1
        else:
            for k in meta:
                diag_cles[k] = diag_cles.get(k, 0) + 1
        if not meta:
            continue
        titre = meta.get("titre")
        if not titre:
            h1 = re.search(r"^#\s+(.+)$", corps, re.M)
            titre = ("(H1) " + h1.group(1).strip()) if h1 else "(sans titre)"
        sc = scenario_de(meta, p)
        if sc == "new_sustainability":
            continue
        total += 1
        annees = len(RE_ANNEE.findall(corps))
        trouves.setdefault(sc, []).append({
            "fichier": str(p),
            "titre": str(titre)[:90],
            "annees_seules": annees,
            "incises": len(RE_INCISE.findall(corps)),
            "kharg": "kharg" in texte.lower(),
            "car": len(corps),
        })

    print(f"{total} article(s) hors new_sustainability\n")
    print(f"[diag] {diag_noms} fichier(s) au nom AAAAMMJJ_HHMMSS_*.md, "
          f"{diag_sans_entete} sans en-tête lisible")
    for d, n in sorted(diag_dossiers.items(), key=lambda x: -x[1])[:10]:
        print(f"[diag]   {n:>4} dans {d}")
    print("[diag] clés d'en-tête les plus fréquentes : " + ", ".join(
        f"{k} ({n})" for k, n in sorted(diag_cles.items(), key=lambda x: -x[1])[:30]))
    print()
    for sc in sorted(trouves):
        liste = [a for a in trouves[sc] if not a["kharg"]]
        # les plus utiles d'abord : années seules, puis incises
        liste.sort(key=lambda a: (a["annees_seules"] > 0, a["incises"], a["fichier"]),
                   reverse=True)
        print(f"== {sc} : {len(trouves[sc])} article(s), "
              f"{len(trouves[sc]) - len(liste)} sur Kharg-9 écarté(s)")
        for a in liste[:args.par_scenario]:
            print(f"  années seules {a['annees_seules']:>2} · incises {a['incises']:>2} "
                  f"· {a['car']:>5} car. · {a['titre']}")
            print(f"      {a['fichier']}")
        print()


if __name__ == "__main__":
    main()
