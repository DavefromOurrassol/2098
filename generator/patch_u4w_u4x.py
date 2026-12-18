#!/usr/bin/env python3
"""
patch_u4w_u4x.py — Ourrassol 2098 (18 décembre 2026)
=====================================================

B9, points 1 et 2 du backlog (défauts trouvés par les tests du 13 décembre).

U4w — scénarios d'une nouvelle entité (décision de David, 13 déc) :
  * generator/hypothese_depuis_texte.py
    - une ligne « Scénarios : … » de l'idée est imposée à l'entité (comme U4d5) ;
    - sans indication, l'entité ne couvre que son scénario de référence
      (`scenario_ref`) ; l'IA ne choisit plus « tous » ;
    - les scénarios imposés par l'appelant (--scenarios) valent aussi pour une
      entité ; un scénario imposé unique devient aussi son `scenario_ref`.
  * gui/static/app.js
    - Articles → « comme entité » impose le scénario de l'article.

U4x — ce qui est enregistré doit être ce qui a été relu :
  * generator/hypothese_depuis_texte.py, ajouter_bloc()
    - après écriture, l'hypothèse relue dans le fichier est comparée au bloc
      envoyé (retour arrière si elle diffère) ;
    - le bloc tel qu'il figure dans le fichier est renvoyé (`bloc_enregistre`).
  * gui/static/app.js
    - après « Ajouter », le bloc relu dans hypotheses.yaml est affiché (Articles,
      Veille, ✨ Nouvelle hypothèse) et la zone de texte passe en lecture seule ;
    - Articles et Veille : un second clic sur ✨ Proposer / Envoyer quand un bloc
      est affiché demande confirmation (double clic), comme U3bf, au lieu de
      remplacer en silence le bloc corrigé par une nouvelle proposition de l'IA.

Usage (depuis la racine du vault) :
    python3 generator/patch_u4w_u4x.py            # aperçu, n'écrit rien
    python3 generator/patch_u4w_u4x.py --apply    # écrit (sauvegardes .bak_u4w)
"""

import argparse
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

TAG = "bak_u4w"
RACINE = Path.cwd()
PY = RACINE / "generator" / "hypothese_depuis_texte.py"
JS = RACINE / "gui" / "static" / "app.js"

# ---------------------------------------------------------------------------
# hypothese_depuis_texte.py
# ---------------------------------------------------------------------------

PY_EDITS = [
    ("prompt entité : règle « scenarios »",
     '''- "scenarios" : "tous", sauf si l'idée limite explicitement l'entité à certains scénarios
  (liste de slugs).''',
     '''- "scenarios" : null, sauf si l'idée contient une ligne « Scénarios : … » (liste de slugs).
  Sans cette ligne, l'entité ne couvrira que son scénario de référence (U4w).'''),

    ("prompt entité : exemple JSON",
     '''"annee_debut": null, "scenarios": "tous",''',
     '''"annee_debut": null, "scenarios": null,'''),

    ("proposer_entite() : scénarios imposés (U4w)",
     '''def proposer_entite(texte, _llm=appeler_llm):
    brut = _llm(construire_prompt_entite(texte))
    if not isinstance(brut, dict):
        raise ValueError("réponse de l'IA inexploitable")
    h, av = normaliser_entite(brut, ids_existants())
''',
     '''def imposer_scenarios_entite_u4w(h, texte, imposes=None):
    """U4w (18 déc 2026) : scénarios d'une nouvelle entité, fixés mécaniquement.
    Ordre : scénarios imposés par l'appelant (--scenarios, Articles), puis ligne
    « Scénarios : … » de l'idée, sinon le seul scénario de référence. Modifie h ;
    retourne les avertissements."""
    av = []
    sc = (imposes or {}).get("scenarios")
    source = "imposés"
    if sc is None:
        sc = scenarios_depuis_idee(texte)
        source = "repris de l'idée"
    valides = None
    if sc is not None:
        valides = [s for s in sc if s in se.SCENARIOS]
        if sc and not valides:
            av.append(f"scénario(s) {source} inconnu(s), ignoré(s) : {sc}")
            valides = None
        elif len(valides) != len(sc):
            av.append(f"scénario(s) {source} inconnu(s) retiré(s) : {[s for s in sc if s not in se.SCENARIOS]}")
    ref = h.get("scenario_ref") or "reference"
    ancien = h.get("scenarios")
    if valides is not None:
        if valides and ref not in valides:
            av.append(f"scenario_ref {ref} hors des scénarios {source} -> {valides[0]}")
            ref = h["scenario_ref"] = valides[0]
        cible = valides if 0 < len(valides) < len(se.SCENARIOS) else "tous"
        msg = f"scénarios {source} : " + (", ".join(cible) if isinstance(cible, list) else "tous")
    else:
        cible = [ref]
        msg = (f"aucune ligne « Scénarios : » : l'entité ne couvre que son scénario de référence "
               f"({ref}) -- l'étendre à la main si besoin")
    if ancien != cible:
        av.append(msg + (f" (l'IA proposait {ancien})" if ancien not in (None, "", []) else ""))
    h["scenarios"] = cible
    return av


def proposer_entite(texte, _llm=appeler_llm, imposes=None):
    brut = _llm(construire_prompt_entite(texte))
    if not isinstance(brut, dict):
        raise ValueError("réponse de l'IA inexploitable")
    h, av = normaliser_entite(brut, ids_existants())
    av += imposer_scenarios_entite_u4w(h, texte, imposes)   # U4w
'''),

    ("proposer() : imposés transmis à l'entité (U4w)",
     '''    if type_force == "entite":   # U3aj : parcours propre, sans date ni impact
        return proposer_entite(texte, _llm)''',
     '''    if type_force == "entite":   # U3aj : parcours propre, sans date ni impact
        return proposer_entite(texte, _llm, imposes)   # U4w'''),

    ("ajouter_bloc() : relecture comparée, bloc enregistré renvoyé (U4x)",
     '''    try:
        ids = [h.get("id") for h in (yaml.safe_load(nouveau) or {}).get("hypotheses") or [] if isinstance(h, dict)]
        if ids.count(res["id"]) != 1:
            raise ValueError(f"l'id {res['id']!r} n'apparaît pas une seule fois après ajout")
    except Exception as e:  # noqa: BLE001 -- retour arrière
        chemin.write_text(original, encoding="utf-8")
        res.update(ok=False, erreurs=[f"ajout annulé, fichier restauré : {e}"])
        return res
    res["message"] = (f"{res['id']} ajoutée à {se.HYPOTHESES_PATH.name} "
                      f"(sauvegarde {chemin.name}.bak_ajout)")
    return res''',
     '''    try:
        relu_texte = chemin.read_text(encoding="utf-8")   # U4x : relu sur le disque
        hyps = [x for x in (yaml.safe_load(relu_texte) or {}).get("hypotheses") or [] if isinstance(x, dict)]
        ids = [x.get("id") for x in hyps]
        if ids.count(res["id"]) != 1:
            raise ValueError(f"l'id {res['id']!r} n'apparaît pas une seule fois après ajout")
        envoye, _ = lire_bloc(texte)
        relu = next(x for x in hyps if x.get("id") == res["id"])
        if relu != envoye:
            raise ValueError("l'hypothèse relue dans le fichier diffère du bloc envoyé")
    except Exception as e:  # noqa: BLE001 -- retour arrière
        chemin.write_text(original, encoding="utf-8")
        res.update(ok=False, erreurs=[f"ajout annulé, fichier restauré : {e}"])
        return res
    lignes_r = relu_texte.splitlines()
    b = _bornes_bloc(lignes_r, res["id"])
    res["bloc_enregistre"] = (textwrap.dedent("\\n".join(lignes_r[b[0]:b[1]])) + "\\n") if b else bloc_yaml(relu)
    res["message"] = (f"{res['id']} ajoutée à {se.HYPOTHESES_PATH.name} "
                      f"(sauvegarde {chemin.name}.bak_ajout) ; relue dans le fichier : identique au bloc envoyé")
    return res'''),
]

# ---------------------------------------------------------------------------
# app.js
# ---------------------------------------------------------------------------

LIB_REMPLACER = "⚠ Cliquer encore : le bloc affiché (et tes corrections) sera remplacé"

JS_EDITS = [
    ("fonction afficherBlocEnregistre() (U4x)",
     '''// U3az : confirmation en deux clics (confirm() peut être bloqué par le navigateur : le clic ne fait alors rien)
function armer2(btn, libelleConfirm) {''',
     '''// U4x (18 déc 2026) : après « Ajouter », montrer le bloc RELU dans hypotheses.yaml, tel qu'enregistré.
// Placé dans la zone de statut : il disparaît au prochain Vérifier / Ajouter.
function afficherBlocEnregistre(zoneStatut, d) {
  if (!zoneStatut || !d || !d.ok || !d.bloc_enregistre) return;
  const t = document.createElement('div');
  t.textContent = 'Bloc enregistré dans hypotheses.yaml (relu dans le fichier) :';
  t.style.cssText = 'font-weight:600;margin-top:6px;color:#2e7d32';
  const pre = document.createElement('pre');
  pre.textContent = d.bloc_enregistre;
  pre.style.cssText = 'font-size:11px;white-space:pre-wrap;border:1px solid #2e7d32;border-radius:4px;padding:6px;margin:4px 0;color:inherit';
  zoneStatut.appendChild(t);
  zoneStatut.appendChild(pre);
}

// U3az : confirmation en deux clics (confirm() peut être bloqué par le navigateur : le clic ne fait alors rien)
function armer2(btn, libelleConfirm) {'''),

    ("Articles → entité : scénario de l'article imposé (U4w)",
     '''      ? await appeler('proposer', texteEntite(), 'entite', {})''',
     '''      ? await appeler('proposer', texteEntite(), 'entite', { scenarios: [article.scenario] })   // U4w'''),

    ("Articles : ✨ Proposer ne remplace plus un bloc en silence (U4x)",
     '''    btn.disabled = true;
    etat.style.color = '';
    etat.textContent = 'Appel IA en cours (hypothese_depuis_texte.py)…';''',
     f'''    if (zone.querySelector('textarea:not([readonly])') && !armer2(btn, '{LIB_REMPLACER}')) return;   // U4x
    btn.disabled = true;
    etat.style.color = '';
    etat.textContent = 'Appel IA en cours (hypothese_depuis_texte.py)…';'''),

    ("Articles : bloc enregistré affiché après Ajouter (U4x)",
     '''      const d = await appeler('ajouter', bloc.value);
      afficher(st, d, d.message ? `✓ ${d.message}` : '');
      if (!d.ok) occupe(false);   // ajout réussi : « Ajouter » reste verrouillé (pas de double ajout)''',
     '''      const d = await appeler('ajouter', bloc.value);
      afficher(st, d, d.message ? `✓ ${d.message}` : '');
      if (!d.ok) occupe(false);   // ajout réussi : « Ajouter » reste verrouillé (pas de double ajout)
      if (d.ok) { bloc.readOnly = true; bloc.style.opacity = '0.6'; afficherBlocEnregistre(st, d); }   // U4x'''),

    ("Veille : ✨ Envoyer ne remplace plus un bloc en silence (U4x)",
     '''  const zone = document.getElementById('veille-proposition');
  if (btn.disabled) return;''',
     f'''  const zone = document.getElementById('veille-proposition');
  if (btn.disabled) return;
  if (zone.querySelector('textarea:not([readonly])') && !armer2(btn, '{LIB_REMPLACER}')) return;   // U4x'''),

    ("Veille : bloc enregistré affiché après Ajouter (U4x)",
     '''    if (d.ok) {
      // Le candidat passe « en hypothèse » ; la suite se fait dans l'onglet Et si ? (mode Simuler).''',
     '''    if (d.ok) {
      bloc.readOnly = true; bloc.style.opacity = '0.6'; afficherBlocEnregistre(statut, d);   // U4x
      // Le candidat passe « en hypothèse » ; la suite se fait dans l'onglet Et si ? (mode Simuler).'''),

    ("✨ Nouvelle hypothèse : bloc enregistré affiché après Ajouter (U4x)",
     '''    if (data.ok) {
      // v7.8.1 : garde-fou contre le double ajout -- l'idée et le bloc sont''',
     '''    if (data.ok) {
      afficherBlocEnregistre(statut, data);   // U4x : le bloc est vidé juste après, on montre ce qui est écrit
      // v7.8.1 : garde-fou contre le double ajout -- l'idée et le bloc sont'''),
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
    ap = argparse.ArgumentParser(description="U4w + U4x (B9, points 1 et 2)")
    ap.add_argument("--apply", action="store_true", help="écrire (sinon aperçu)")
    args = ap.parse_args()

    for f in (PY, JS):
        if not f.exists():
            sys.exit(f"✗ {f} introuvable : lancer depuis la racine du vault")

    py_neuf, e1 = appliquer_edits(PY.read_text(encoding="utf-8"), PY_EDITS, PY.name)
    js_neuf, e2 = appliquer_edits(JS.read_text(encoding="utf-8"), JS_EDITS, JS.name)
    erreurs = e1 + e2
    if erreurs:
        for e in erreurs:
            print(f"  ✗ {e}")
        sys.exit("✗ rien n'est écrit")

    # Contrôles de syntaxe sur des copies temporaires
    tmp_py = PY.with_name(PY.name + ".tmp_u4w.py")
    tmp_js = JS.with_name(JS.name + ".tmp_u4w.js")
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
        cache = PY.parent / "__pycache__"
        for c in cache.glob(PY.name.replace(".py", "") + ".tmp_u4w*.pyc") if cache.is_dir() else []:
            c.unlink()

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
