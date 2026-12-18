#!/usr/bin/env python3
"""
patch_b9_petits_1.py — Ourrassol 2098 (18 décembre 2026)
=========================================================

B9, petits correctifs, premier lot (points 7, 8, 9, 12, 15 du backlog).
À appliquer APRÈS patch_u4w_u4x.py et patch_b9_u4y_u4ab.py.

  n° 7  (U4ac) statut « injecté partiellement » pour une entité dont des instances sont en
        erreur : et_si_injecter.py note le résultat de l'injection dans le dossier,
        et_si_dossiers.py en tient compte (les entités injectées AVANT ce patch restent
        « injecté »).
  n° 8  (U4ad) id d'hypothèse calculé avec slugs.slugify (« Nœud » -> noeud, plus n_ud).
  n° 9  (U4ae) doublon d'entité refusé AVANT l'appel IA quand l'idée commence par le nom
        exact d'une entité existante (« Exécutif Militaro-Civil du Régime, … »).
  n° 12 (U4af) « Retiré de l'entrée à l'injection » : « … » quand le fait est coupé.
  n° 15 (U4ag) Sauter / Inclure (étapes ③ et ④) vidés quand on change d'hypothèse.

Fichiers : generator/hypothese_depuis_texte.py, generator/et_si_dossiers.py,
generator/et_si_injecter.py, gui/static/app.js (app.py inchangé).

Usage (depuis la racine du vault) :
    python3 generator/patch_b9_petits_1.py            # aperçu, n'écrit rien
    python3 generator/patch_b9_petits_1.py --apply    # écrit (sauvegardes .bak_b9p1)
"""

import argparse
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

TAG = "bak_b9p1"
RACINE = Path.cwd()
GEN = RACINE / "generator"
HYP = GEN / "hypothese_depuis_texte.py"
DOS = GEN / "et_si_dossiers.py"
INJ = GEN / "et_si_injecter.py"
JS = RACINE / "gui" / "static" / "app.js"

PREREQUIS = {HYP: "def controle_slugs_u4z("}   # patch_b9_u4y_u4ab.py appliqué

EDITS = {
    HYP: [
        ("n° 8 : id calculé avec slugs.slugify (U4ad)",
         '''def slugifier(texte):
    t = unicodedata.normalize("NFKD", str(texte or "").lower())''',
         '''def slugifier(texte):
    try:   # U4ad : même slug que le reste du vault (« Nœud » -> noeud, pas n_ud)
        from slugs import slugify as _s
        return _s(str(texte or ""))[:60].rstrip("_")
    except Exception:  # noqa: BLE001 -- repli local
        pass
    t = unicodedata.normalize("NFKD", str(texte or "").lower())
    t = t.replace("œ", "oe").replace("æ", "ae").replace("ß", "ss")'''),

        ("n° 9 : doublon d'entité contrôlé avant l'appel IA (U4ae)",
         '''def proposer_entite(texte, _llm=appeler_llm, imposes=None):
    brut = _llm(construire_prompt_entite(texte))''',
         '''def nom_en_tete_u4ae(texte):
    """U4ae : nom placé en tête de l'idée (avant la première virgule, le premier point,
    deux-points ou parenthèse, « qui », « dont »). None s'il est trop court ou trop long
    pour être un nom (moins de 2 mots hors articles, plus de 10 mots)."""
    t = re.sub(r"(?i)^\\s*nom\\s*:\\s*", "", str(texte or "").strip())
    tete = re.split(r"[,.;:(\\n]|\\s(?:qui|dont|cité|citée)\\s", t, maxsplit=1)[0].strip(" «»\\"'")
    mots = [m for m in re.split(r"[\\s'’]+", tete) if m and m.lower() not in ARTICLES_ENTITE]
    return tete if 2 <= len(mots) <= 10 else None


def proposer_entite(texte, _llm=appeler_llm, imposes=None):
    tete = nom_en_tete_u4ae(texte)   # U4ae : refus avant de payer un appel IA
    if tete:
        e_dup, _ = controle_doublon_entite(tete)
        if e_dup:
            raise ValueError(f"« {tete} » (en tête de l'idée) : {e_dup[0]} -- refusé avant l'appel IA")
    brut = _llm(construire_prompt_entite(texte))'''),
    ],

    DOS: [
        ("n° 7 : statut « injecté partiellement » d'une entité (U4ac)",
         '''    if entite_existe(slug_entite((dec.get("entree") or {}).get("nom"))):
        return "injecté"
    return "adopté, en attente d'injection"''',
         '''    if entite_existe(slug_entite((dec.get("entree") or {}).get("nom"))):
        stats = (dec.get("injection") or {}).get("instance_stats") or {}   # U4ac
        return "injecté partiellement" if stats.get("errors") else "injecté"
    return "adopté, en attente d'injection"


def noter_injection_entite(hid, instance_stats):
    """U4ac : résultat de l'injection d'une entité (et_si_injecter.py), pour le statut."""
    data = charger()
    dec = (data.get(hid) or {}).get("decision")
    if not isinstance(dec, dict):
        return
    dec["injection"] = {"date": _maintenant(), "instance_stats": instance_stats or {}}
    sauver(data)'''),

        ("n° 7 : annuler la décision d'une entité partiellement injectée (U4ac)",
         '''        if st == "injecté":
            msgs.append(f"⚠ l'entité {slug} reste dans le vault (entites/{slug}.md) : "''',
         '''        if st.startswith("injecté"):   # U4ac : aussi « injecté partiellement »
            msgs.append(f"⚠ l'entité {slug} reste dans le vault (entites/{slug}.md) : "'''),
    ],

    INJ: [
        ("n° 7 : résultat de l'injection d'une entité noté dans son dossier (U4ac)",
         '''    _relancer_localisation_u3ba(sortie)   # U3ba
    st_i = res.get("instance_stats") or {}''',
         '''    _relancer_localisation_u3ba(sortie)   # U3ba
    st_i = res.get("instance_stats") or {}
    ed.noter_injection_entite(hid, st_i)   # U4ac'''),

        ("n° 12 : « … » quand un fait retiré est coupé (U4af)",
         '''                retires.append(f"fait ({sc}) : {' '.join(str(f.get('fait')).split())[:100]}")''',
         '''                txt_ = ' '.join(str(f.get('fait')).split())   # U4af
                retires.append(f"fait ({sc}) : {txt_[:100] + ('…' if len(txt_) > 100 else '')}")'''),
    ],

    JS: [
        ("n° 15 : Sauter / Inclure vidés au changement d'hypothèse (U4ag)",
         '''  window._parcoursActualiser = () => { if (wrapper.isConnected) actualiser(); };''',
         '''  let hidVuU4ag = null;   // U4ag : Sauter / Inclure propres à une hypothèse
  window._parcoursActualiser = () => {
    if (!wrapper.isConnected) return;
    const l_ = listeHyp();
    const h_ = l_ ? l_.value : '';
    if (h_ !== hidVuU4ag) {
      [sauter, inclure, sauter3, inclure3].forEach(c => { if (c) c.value = ''; });
      hidVuU4ag = h_;
    }
    actualiser();
  };'''),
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
            tmp = f.with_name(f.name + ".tmp_b9p1" + f.suffix)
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
    ap = argparse.ArgumentParser(description="B9, petits correctifs (7, 8, 9, 12, 15)")
    ap.add_argument("--apply", action="store_true", help="écrire (sinon aperçu)")
    args = ap.parse_args()

    for f in EDITS:
        if not f.exists():
            sys.exit(f"✗ {f} introuvable : lancer depuis la racine du vault")
    for f, marque in PREREQUIS.items():
        if marque not in f.read_text(encoding="utf-8"):
            sys.exit("✗ patch_b9_u4y_u4ab.py doit être appliqué d'abord")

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
