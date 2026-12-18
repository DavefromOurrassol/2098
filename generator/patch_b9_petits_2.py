#!/usr/bin/env python3
"""
patch_b9_petits_2.py — Ourrassol 2098 (18 décembre 2026)
=========================================================

B9, petits correctifs, second lot (points 13, 14, 16, 17 du backlog).
Indépendant de patch_b9_petits_1.py (fichiers différents, sauf app.js : ancres distinctes).

  n° 13 (U4ah) portée d'un événement limité à UN scénario (souvent tiré d'un article) : plus
        « globale » par défaut, la portée est à choisir à l'adoption (liste « Portée » de
        l'étape ②). Un événement à plusieurs scénarios garde « globale » ; une wild card aussi.
        Vaut pour les simulations lancées après le patch.
  n° 14 (U4ai) options payantes grisées pour un signal dès l'étape ① : le type est lu dans la
        fiche de l'hypothèse (avant simulation, le dossier ne connaît pas encore le type).
  n° 16 (U4aj) Lecture IA, carte : une « partition » en une seule partie devient une
        `nouvelle_zone` (ou un `absorber`) au lieu d'être écartée ; correction listée.
  n° 17 (U4ak) relocalisation : un événement rangé dans une sous-zone « à répartir » (ou sous
        la zone que le pays quitte) est signalé dans l'aperçu ④ et dans la check-list ⑤.

Fichiers : generator/simuler_et_si.py, generator/appliquer_et_si.py, gui/static/app.js.

Usage (depuis la racine du vault) :
    python3 generator/patch_b9_petits_2.py            # aperçu, n'écrit rien
    python3 generator/patch_b9_petits_2.py --apply    # écrit (sauvegardes .bak_b9p2)
"""

import argparse
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

TAG = "bak_b9p2"
RACINE = Path.cwd()
GEN = RACINE / "generator"
SIM = GEN / "simuler_et_si.py"
APP = GEN / "appliquer_et_si.py"
JS = RACINE / "gui" / "static" / "app.js"

EDITS = {
    SIM: [
        ("n° 13 : portée à choisir pour un événement d'un seul scénario (U4ah)",
         '''              "portee": "<locale | regionale | continentale | globale>" if geo else "globale",''',
         '''              # U4ah : un seul scénario (souvent un article) -> portée à choisir à l'adoption
              "portee": ("<locale | regionale | continentale | globale>"
                         if geo or (len(scen) == 1 and not est_wild_card(hyp)) else "globale"),'''),

        ("n° 16 : partition en une seule partie convertie (U4aj)",
         '''        pays_vus.add(_plie(pays))
        if action == "partition":''',
         '''        pays_vus.add(_plie(pays))
        parties_u4aj = g.get("parties")
        if action == "partition" and isinstance(parties_u4aj, list) and len(parties_u4aj) == 1 \\
                and isinstance(parties_u4aj[0], dict):   # U4aj : une seule partie = pas une partition
            p1 = parties_u4aj[0]
            portion1 = " ".join(str(p1.get("portion") or "").split())
            if isinstance(p1.get("nouvelle_zone"), dict) and not p1.get("zone"):
                g, action = dict(g, action="nouvelle_zone", nouvelle_zone=p1["nouvelle_zone"]), "nouvelle_zone"
            elif p1.get("zone") and not p1.get("nouvelle_zone"):
                g, action = dict(g, action="absorber", zone=p1["zone"]), "absorber"
            if action != "partition":
                corrigees.append(f"carte : partition de {pays} en une seule partie -> {action}"
                                 + (f" (portion « {portion1} » ignorée : le pays entier change de mains)"
                                    if portion1 else ""))
        if action == "partition":'''),
    ],

    APP: [
        ("n° 17 : événement dans une sous-zone à répartir, détection (U4ak)",
         '''def relocaliser_evenement(hid, sc, avant, apres):''',
         '''def evenement_a_verifier_u4ak(hid, o):
    """U4ak : zone de l'événement à vérifier à la main quand relocalisation_prevue() ne la
    change pas : sous-zone « à répartir », ou zone placée sous une zone qui porte le pays
    quitté. None si l'événement est dans la cible ou dans une sous-zone qui suit le pays."""
    zev = zone_evenement(hid, o["sc"])
    if not zev or zev == o["cible"]:
        return None
    zs = {z.get("slug"): z for z in zones_geo(o["sc"])}
    chaine, s, vus = [], zev, set()
    while s and s not in vus:
        vus.add(s)
        chaine.append(s)
        s = (zs.get(s) or {}).get("parent")
    suivent = set(o.get("simples") or []) | {o["cible"]}
    if any(c in suivent for c in chaine):
        return None
    a_rep = {x.get("slug") for x in o.get("a_repartir") or []}
    if any(c in a_rep for c in chaine):
        return zev
    if any(porte_pays(zs.get(c), o["pays"]) or porte_pays_cite(zs.get(c), o["pays"]) for c in chaine[1:]):
        return zev
    return None


def relocaliser_evenement(hid, sc, avant, apres):'''),

        ("n° 17 : événement à vérifier, signalé dans l'aperçu ④ (U4ak)",
         '''                if rl:
                    o["reloc"] = rl
                    notes[o["n"]] = "\\n         → ".join(x for x in (
                        notes[o["n"]], f"événement `{a.id}_{o['sc']}` relocalisé : `{rl[0]}` → `{rl[1]}`") if x)''',
         '''                if rl:
                    o["reloc"] = rl
                    notes[o["n"]] = "\\n         → ".join(x for x in (
                        notes[o["n"]], f"événement `{a.id}_{o['sc']}` relocalisé : `{rl[0]}` → `{rl[1]}`") if x)
                else:
                    zv_ = evenement_a_verifier_u4ak(a.id, o)   # U4ak
                    if zv_:
                        o["reloc_a_main"] = zv_
                        notes[o["n"]] = "\\n         → ".join(x for x in (
                            notes[o["n"]], f"⚠ événement `{a.id}_{o['sc']}` rangé dans `{zv_}`, non relocalisé : "
                            f"sa zone est à vérifier à la main (étape ⑤)") if x)'''),

        ("n° 17 : événement à vérifier, case de la check-list ⑤ (U4ak)",
         '''            for o in cartes:
                for s in o.get("a_repartir") or []:''',
         '''            for o in cartes:
                if o.get("reloc_a_main"):   # U4ak
                    case(f"Événement `event_instances/{hid}_{sc}.md` : rangé dans `{o['reloc_a_main']}`, qui ne "
                         f"suit pas {o['pays']} vers `{o['cible']}`. Vérifier `localisation.zone` (la garder, "
                         f"ou la passer à `{o['cible']}`).")
                for s in o.get("a_repartir") or []:'''),
    ],

    JS: [
        ("n° 14 : type lu dans la fiche de l'hypothèse (U4ai)",
         '''    typeCourant = e.type || 'evenement';   // U2f''',
         '''    // U4ai : avant simulation, le dossier ne connaît pas le type (un signal y passait pour un événement)
    typeCourant = (e.hypothese && e.hypothese.type) || e.type || 'evenement';   // U2f'''),
    ],
}


def appliquer_edits(texte, edits, nom):
    erreurs = []
    for libelle, ancien, neuf in edits:
        if neuf in texte:
            erreurs.append(f"{nom} : « {libelle} » semble déjà appliqué")
            continue
        n = texte.count(ancien)
        if n != 1:
            erreurs.append(f"{nom} : ancre de « {libelle} » trouvée {n} fois (attendu : 1)")
            continue
        texte = texte.replace(ancien, neuf)
        print(f"  ✓ {nom} : {libelle}")
    return texte, erreurs


def controler_syntaxe(neufs):
    tmps = []
    try:
        for f, txt in neufs.items():
            tmp = f.with_name(f.name + ".tmp_b9p2" + f.suffix)
            tmps.append(tmp)
            tmp.write_text(txt, encoding="utf-8")
            if f.suffix == ".py":
                py_compile.compile(str(tmp), doraise=True)
                print(f"  ✓ syntaxe Python : {f.name}")
            else:
                try:
                    r = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True, timeout=60)
                except FileNotFoundError:
                    print("  · node absent : contrôle JavaScript sauté")
                    continue
                if r.returncode == 0:
                    print(f"  ✓ syntaxe JavaScript : {f.name}")
                elif "||=" in txt and "Unexpected token" in (r.stderr or ""):
                    print("  · node trop ancien : contrôle JavaScript sauté")
                else:
                    sys.exit(f"✗ syntaxe JavaScript :\n{(r.stderr or r.stdout)[-1500:]}\nrien n'est écrit")
    except py_compile.PyCompileError as e:
        sys.exit(f"✗ syntaxe Python : {e}\nrien n'est écrit")
    finally:
        for t in tmps:
            if t.exists():
                t.unlink()


def main():
    ap = argparse.ArgumentParser(description="B9, petits correctifs (13, 14, 16, 17)")
    ap.add_argument("--apply", action="store_true", help="écrire (sinon aperçu)")
    args = ap.parse_args()
    for f in EDITS:
        if not f.exists():
            sys.exit(f"✗ {f} introuvable : lancer depuis la racine du vault")
    neufs, erreurs = {}, []
    for f, edits in EDITS.items():
        neufs[f], e = appliquer_edits(f.read_text(encoding="utf-8"), edits, f.name)
        erreurs += e
    if erreurs:
        for e in erreurs:
            print(f"  ✗ {e}")
        sys.exit("✗ rien n'est écrit")
    controler_syntaxe(neufs)
    if not args.apply:
        print("\nAperçu seulement : relancer avec --apply pour écrire.")
        return
    for f, neuf in neufs.items():
        shutil.copy(f, f.with_name(f.name + "." + TAG))
        f.write_text(neuf, encoding="utf-8")
        print(f"  → {f.relative_to(RACINE)} écrit (sauvegarde {f.name}.{TAG})")
    print("\nFait. app.py inchangé : pas besoin de relancer Flask. Dans le navigateur : Cmd-Maj-R.")


if __name__ == "__main__":
    main()
