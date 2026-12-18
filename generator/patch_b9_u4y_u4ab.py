#!/usr/bin/env python3
"""
patch_b9_u4y_u4ab.py — Ourrassol 2098 (18 décembre 2026)
=========================================================

B9, points 3 à 6 du backlog (défauts trouvés par les tests du 13 décembre),
à appliquer APRÈS patch_u4w_u4x.py.

U4y  — acteurs propres à un monde dans un SIGNAL : un signal couvre toujours les
       6 scénarios ; controle_acteurs_propres() (U4l) s'applique désormais aux
       signaux comme aux wild cards (erreur), à ✨ Proposer et à Vérifier / Ajouter.
       Consigne ajoutée au prompt pour les signaux.
U4z  — identifiant technique recopié dans les textes (`pacte_forteresses_souveraines`) :
       tout mot en snake_case dans le nom, la description ou une contrainte est
       une erreur, pour tous les types (événement, signal, entité).
U4aa — contrainte inventée sur un événement d'article : seule la citation exacte de
       l'article reste imposée ; les autres contraintes proposées par l'IA sont
       retirées (⚠, à remettre à la main si l'article les dit vraiment).
U4ab — description d'entité depuis Articles : la description reprend le texte saisi
       (ce que l'article en dit) au lieu d'une phrase creuse de l'IA ; le scénario
       n'est plus écrit dans le texte envoyé (il est imposé depuis U4w) ; U4s
       (scénario nommé) et U4z sont contrôlés dès ✨ Proposer pour une entité.

Fichiers : generator/hypothese_depuis_texte.py, gui/static/app.js (app.py inchangé).

Usage (depuis la racine du vault) :
    python3 generator/patch_b9_u4y_u4ab.py            # aperçu, n'écrit rien
    python3 generator/patch_b9_u4y_u4ab.py --apply    # écrit (sauvegardes .bak_u4y)
"""

import argparse
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

TAG = "bak_u4y"
RACINE = Path.cwd()
PY = RACINE / "generator" / "hypothese_depuis_texte.py"
JS = RACINE / "gui" / "static" / "app.js"

PREREQUIS = "def imposer_scenarios_entite_u4w("   # patch_u4w_u4x.py appliqué

PY_EDITS = [
    ("prompt : un signal ne nomme aucun acteur propre à un monde (U4y)",
     '''polarité par scénario (dictionnaire des 6 scénarios) si le sens en dépend.''',
     '''polarité par scénario (dictionnaire des 6 scénarios) si le sens en dépend.
  Un signal vaut dans les 6 scénarios : n'y nomme aucun acteur, lieu ou institution propre à
  l'un d'eux (le lore diffère d'un monde à l'autre) ; désigne-les par leur fonction.'''),

    ("prompt : événement d'article, aucune contrainte en plus de la citation (U4aa)",
     '''f"Au-delà de {ARTICLE_FORCE_MAX}, la force sera ramenée.\\n\\n")''',
     '''f"Au-delà de {ARTICLE_FORCE_MAX}, la force sera ramenée. \\"contraintes\\" : liste vide "
                       "(la citation exacte de l'article sera seule imposée).\\n\\n")   # U4aa'''),

    ("prompt entité : ligne « Source : » jamais recopiée (U4ab)",
     '''- "description" : 1 à 4 phrases qui reprennent UNIQUEMENT ce que dit l'idée, avec ses mots.
  N'ajoute AUCUN fait, date, lieu, chiffre ou acteur absent de l'idée : une idée courte donne
  une description courte.''',
     '''- "description" : 1 à 4 phrases qui reprennent UNIQUEMENT ce que dit l'idée, avec ses mots.
  N'ajoute AUCUN fait, date, lieu, chiffre ou acteur absent de l'idée : une idée courte donne
  une description courte. Ne recopie jamais une ligne « Source : … » ni un nom de scénario.'''),

    ("proposer_entite() : description d'article, U4s et U4z dès la proposition (U4ab)",
     '''    av += imposer_scenarios_entite_u4w(h, texte, imposes)   # U4w
    _, erreurs, av2 = se.verifier_hypothese(dict(h), valid_vars(), dyn)
    e_dup, a_dup = controle_doublon_entite(h.get("nom"))   # U3ak
    erreurs = list(erreurs) + e_dup''',
     '''    av += imposer_scenarios_entite_u4w(h, texte, imposes)   # U4w
    av += description_entite_article_u4ab(h, texte)   # U4ab
    _, erreurs, av2 = se.verifier_hypothese(dict(h), valid_vars(), dyn)
    e_dup, a_dup = controle_doublon_entite(h.get("nom"))   # U3ak
    erreurs = list(erreurs) + e_dup
    erreurs += controle_scenarios_nommes_u4s(h) + controle_slugs_u4z(h)   # U4ab'''),

    ("fonctions U4z (slugs), U4aa (contraintes d'article), U4ab (description d'entité)",
     '''def proposer(texte, _llm=appeler_llm, type_force=None, imposes=None):''',
     '''# ---------------------------------------------------------------------------
# U4z, U4aa, U4ab (18 déc 2026) : défauts trouvés par les tests du 13 décembre
# ---------------------------------------------------------------------------

_SLUG_TECH_U4Z = re.compile(r"(?<![\\w/.-])[a-z0-9]+(?:_[a-z0-9]+)+(?![\\w/-])")


def controle_slugs_u4z(h):
    """U4z : erreurs pour chaque identifiant technique (snake_case) recopié dans le nom,
    la description ou une contrainte. Ces textes sont lus par l'IA comme des faits en
    clair ; un slug y fait fuir un acteur (et son scénario) sous une forme illisible."""
    h = h or {}
    contraintes = h.get("contraintes") or []
    if isinstance(contraintes, str):
        contraintes = [contraintes]
    champs = [("nom", h.get("nom")), ("description", h.get("description"))]
    champs += [(f"contrainte {i}", c) for i, c in enumerate(contraintes, 1)]
    msgs = []
    for libelle, texte in champs:
        trouves = sorted(set(_SLUG_TECH_U4Z.findall(str(texte or ""))))
        if trouves:
            msgs.append(f"{libelle} : identifiant technique recopié ({', '.join(trouves)}) -- écrire le nom "
                        f"en clair, ou le désigner par sa fonction")
    return msgs


def _citation_plate_u4aa(s):
    s = " ".join(str(s or "").replace("*", "").split()).strip("«» ").strip()
    return " ".join(s.replace("«", " ").replace("»", " ").split()).lower()


def contraintes_article_u4aa(h, citation):
    """U4aa : événement tiré d'un article -- seule la citation exacte reste en contrainte.
    Modifie h ; retourne les avertissements."""
    cit = _citation_plate_u4aa(citation)
    gardees, retirees = [], []
    for c in h.get("contraintes") or []:
        (gardees if cit and cit in _citation_plate_u4aa(c) else retirees).append(c)
    if not retirees:
        return []
    if gardees:
        h["contraintes"] = gardees
    else:
        h.pop("contraintes", None)
    return ["événement d'article : seule la citation est imposée ; contrainte(s) de l'IA retirée(s) : "
            + " | ".join(f"« {c} »" for c in retirees) + " (à remettre à la main si l'article le dit)"]


def description_entite_article_u4ab(h, texte):
    """U4ab : entité créée depuis l'onglet Articles (texte terminé par « Source : article
    <fichier>.md. ») -- la description reprend le texte saisi, ce que l'article en dit.
    Modifie h ; retourne les avertissements."""
    m = re.match(r"(?s)^(.*?)\\s*Source\\s*:\\s*article\\s+\\S+?\\.md\\.?\\s*$", str(texte or "").strip())
    saisi = " ".join((m.group(1) if m else "").split())
    if not saisi:
        return []
    if h.get("description") == saisi:
        return []
    h["description"] = saisi
    return ["entité d'article : description reprise du texte saisi (ce que l'article en dit)"]


def proposer(texte, _llm=appeler_llm, type_force=None, imposes=None):'''),

    ("proposer() : U4aa, U4y, U4z",
     '''    if (imposes or {}).get("citation") and not wild and h.get("type") != "signal":   # U4n
        av += plafonner_article_u4n(h)
    av += aligner_suffixe_id_u4p(h, ids_existants())   # U4p
    _, erreurs, av2 = se.verifier_hypothese(dict(h), variables, dyn)
    erreurs = list(erreurs) + se.controle_wild_cards(h)   # U4a
    if wild:   # U4l
        erreurs += controle_acteurs_propres(h)
    erreurs += controle_scenarios_nommes_u4s(h)   # U4s''',
     '''    if (imposes or {}).get("citation") and not wild and h.get("type") != "signal":   # U4n
        av += plafonner_article_u4n(h)
        av += contraintes_article_u4aa(h, imposes["citation"])   # U4aa
    av += aligner_suffixe_id_u4p(h, ids_existants())   # U4p
    _, erreurs, av2 = se.verifier_hypothese(dict(h), variables, dyn)
    erreurs = list(erreurs) + se.controle_wild_cards(h)   # U4a
    if wild or h.get("type") == "signal":   # U4l, U4y : un signal couvre les 6 scénarios
        erreurs += controle_acteurs_propres(h)
    erreurs += controle_scenarios_nommes_u4s(h)   # U4s
    erreurs += controle_slugs_u4z(h)   # U4z'''),

    ("verifier_bloc() : U4y, U4z",
     '''    if se.est_wild_card(h):   # U4l
        err2 += controle_acteurs_propres(h)
    err2 += controle_scenarios_nommes_u4s(h)   # U4s''',
     '''    if se.est_wild_card(h) or str(h.get("type") or "").strip().lower() == "signal":   # U4l, U4y
        err2 += controle_acteurs_propres(h)
    err2 += controle_scenarios_nommes_u4s(h)   # U4s
    err2 += controle_slugs_u4z(h)   # U4z'''),
]

JS_EDITS = [
    ("Articles → entité : le scénario n'est plus écrit dans le texte envoyé (U4ab)",
     '''    champEntite.value.trim(),
    `Située dans le scénario ${article.scenario}.`,
    `Source : article ${article.fichier}.`,''',
     '''    champEntite.value.trim(),   // U4ab : le scénario est imposé à part (U4w), pas écrit ici
    `Source : article ${article.fichier}.`,'''),
]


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


def main():
    ap = argparse.ArgumentParser(description="U4y, U4z, U4aa, U4ab (B9, points 3 à 6)")
    ap.add_argument("--apply", action="store_true", help="écrire (sinon aperçu)")
    args = ap.parse_args()

    for f in (PY, JS):
        if not f.exists():
            sys.exit(f"✗ {f} introuvable : lancer depuis la racine du vault")
    py_txt = PY.read_text(encoding="utf-8")
    if PREREQUIS not in py_txt:
        sys.exit("✗ patch_u4w_u4x.py doit être appliqué d'abord")

    py_neuf, e1 = appliquer_edits(py_txt, PY_EDITS, PY.name)
    js_neuf, e2 = appliquer_edits(JS.read_text(encoding="utf-8"), JS_EDITS, JS.name)
    erreurs = e1 + e2
    if erreurs:
        for e in erreurs:
            print(f"  ✗ {e}")
        sys.exit("✗ rien n'est écrit")

    tmp_py = PY.with_name(PY.name + ".tmp_u4y.py")
    tmp_js = JS.with_name(JS.name + ".tmp_u4y.js")
    try:
        tmp_py.write_text(py_neuf, encoding="utf-8")
        py_compile.compile(str(tmp_py), doraise=True)
        print("  ✓ syntaxe Python")
        tmp_js.write_text(js_neuf, encoding="utf-8")
        try:
            r = subprocess.run(["node", "--check", str(tmp_js)], capture_output=True, text=True, timeout=60)
            if r.returncode == 0:
                print("  ✓ syntaxe JavaScript (node --check)")
            elif "||=" in js_neuf and "Unexpected token" in (r.stderr or ""):
                print("  · node trop ancien : contrôle JavaScript sauté")
            else:
                sys.exit(f"✗ syntaxe JavaScript :\n{(r.stderr or r.stdout)[-1500:]}\nrien n'est écrit")
        except FileNotFoundError:
            print("  · node absent : contrôle JavaScript sauté")
    except py_compile.PyCompileError as e:
        sys.exit(f"✗ syntaxe Python : {e}\nrien n'est écrit")
    finally:
        for t in (tmp_py, tmp_js):
            if t.exists():
                t.unlink()

    if not args.apply:
        print("\nAperçu seulement : relancer avec --apply pour écrire.")
        return
    for f, neuf in ((PY, py_neuf), (JS, js_neuf)):
        shutil.copy(f, f.with_name(f.name + "." + TAG))
        f.write_text(neuf, encoding="utf-8")
        print(f"  → {f.relative_to(RACINE)} écrit (sauvegarde {f.name}.{TAG})")
    print("\nFait. app.py inchangé : pas besoin de relancer Flask. Dans le navigateur : Cmd-Maj-R.")


if __name__ == "__main__":
    main()
