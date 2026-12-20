#!/usr/bin/env python3
"""
et_si_injecter.py — Ourrassol 2098 (S27, refonte du panneau, 17 octobre 2026)
============================================================================

Injecte UNE hypothèse adoptée, sans traiter le reste de la queue : prend son
entrée dans evenements_custom/queue.yaml (celle écrite par « Adopter » : même
id et source et_si_<id>), la passe à inject_custom_events.py --idea, puis la
retire de la queue (sauvegarde .bak_et_si) — comme le fait le mode custom pour
toute idée traitée. Le résultat est enregistré par inject_custom_events.py dans
processed.yaml / needs_review.yaml, et le cycle post-injection s'enchaîne.

Le bouton « Injecter des événements » (toute la queue) reste disponible ; une
hypothèse ne peut pas être injectée deux fois, puisque son entrée quitte la
queue dès qu'elle est traitée.

--dry-run : appels IA réels, rien n'est écrit, l'entrée reste dans la queue.

USAGE
    python3 generator/et_si_injecter.py --id <hypothèse> [--dry-run]
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

GEN = Path(__file__).resolve().parent
sys.path.insert(0, str(GEN))
import et_si_dossiers as ed  # noqa: E402

TIMEOUT = 900  # secondes : appels IA par scénario + cycle post-injection


def _plan(hid):
    """PATCH_S27_SAUTER : (data, ops) de la phase 4 — mêmes numéros qu'à l'étape ④."""
    import appliquer_et_si as ap
    src = ap.APP_DIR / f"{hid}.json"
    if not src.exists():
        sys.exit(f"✗ {src.name} absent : simuler l'hypothèse d'abord.")
    data = json.loads(src.read_text(encoding="utf-8"))
    ops, _ = ap.construire_plan(data)
    return data, ops


def _nombres(s):
    import re
    return {int(x) for x in re.findall(r"\d+", s or "")}


def _ecartees(ops, sauter, inclure):
    """Numéros que l'étape ④ n'appliquera pas : « Sauter », plus les ⚠ non repris par « Inclure »."""
    return {o["n"] for o in ops if o["n"] in sauter
            or (o.get("alerte") and not str(o["alerte"]).startswith("déjà") and o["n"] not in inclure)}


def _retirer_sautees(entree, ops, ecartees):
    """Copie de l'entrée sans les faits imposés ni les acteurs des opérations écartées."""
    import copy
    slugs = {o.get("instance") or o.get("zone") for o in ops
             if o["n"] in ecartees and o["genre"] in ("trajectoire", "disparition", "zone")}
    slugs.discard(None)
    e = copy.deepcopy(entree)
    retires = []
    for sc, faits in (e.get("faits_imposes") or {}).items():
        garde = []
        for f in faits or []:
            if isinstance(f, dict) and f.get("slug") in slugs:
                txt_ = ' '.join(str(f.get('fait')).split())   # U4af
                retires.append(f"fait ({sc}) : {txt_[:100] + ('…' if len(txt_) > 100 else '')}")
            else:
                garde.append(f)
        e["faits_imposes"][sc] = garde
    acteurs = e.get("acteurs_hint") or []
    retires += [f"acteur : {s}" for s in acteurs if s in slugs]
    e["acteurs_hint"] = [s for s in acteurs if s not in slugs]
    if "acteurs_hint_count" in e:
        e["acteurs_hint_count"] = len(e["acteurs_hint"])
    return e, retires


def _relancer_localisation_u3ba(sortie):
    """U3ba : si l'extraction de localisation du cycle post-injection a signalé des
    erreurs, une seule nouvelle tentative ; puis un message clair."""
    import re
    m = re.search(r"Erreurs\s*:\s*(\d+)", sortie or "")
    if not m or int(m.group(1)) == 0:
        return
    print(f"\n⚠ localisation : {m.group(1)} fiche(s) sans zone après l'extraction automatique — "
          f"nouvelle tentative…")
    try:
        r = subprocess.run([sys.executable, str(GEN / "extract_localisation.py")], cwd=GEN,
                           capture_output=True, text=True, timeout=900, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as e:
        print(f"⚠ localisation : relance impossible ({e}) — lancer « python3 generator/extract_localisation.py » "
              f"à la main.")
        return
    m2 = re.search(r"Erreurs\s*:\s*(\d+)", r.stdout or "")
    if r.returncode == 0 and m2 and int(m2.group(1)) == 0:
        print("✓ localisation complétée à la deuxième tentative.")
    else:
        print("⚠ localisation : il reste des fiches sans zone — lancer « python3 generator/extract_localisation.py » "
              "(voir documentation/need_action/localisation_review.md).")


def _injecter_entite(hid, a):
    """U3al : injecte UNE entité adoptée (create_entities_and_instances.py --idea),
    sans lire ni écrire entites_custom/queue.yaml."""
    if a.plan and getattr(a, "json", False):   # R3
        print(json.dumps({"ok": True, "ops": []}))
        return
    if a.plan:
        print(f"{hid} est une entité : pas de liste à l'étape ④ (ni carte, ni zones), rien à sauter.")
        return
    st = ed.statut(hid)
    if st != "adopté, en attente d'injection":
        sys.exit(f"✗ {hid} est « {st} » : seule une hypothèse « adopté, en attente d'injection » "
                 f"peut être injectée ici.")
    idee = ((ed.charger().get(hid) or {}).get("decision") or {}).get("entree") or {}
    if not idee.get("nom"):
        sys.exit(f"✗ {hid} : décision sans entrée d'entité (annuler la décision et adopter de nouveau).")
    cmd = [sys.executable, str(GEN / "create_entities_and_instances.py"),
           "--idea", json.dumps(idee, ensure_ascii=False, default=str), "--json"]
    if a.dry_run:
        cmd.append("--dry-run")
    print(("SIMULATION (appels IA réels, rien écrit)" if a.dry_run else "INJECTION")
          + f" — {hid} (entité « {idee.get('nom')} », {idee.get('category')})\n")
    try:
        r = subprocess.run(cmd, cwd=GEN, capture_output=True, text=True, timeout=TIMEOUT,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        sys.exit(f"✗ délai dépassé ({TIMEOUT} s) : vérifier entites/ avant de relancer.")
    sortie = (r.stdout + ("\n" + r.stderr if r.stderr.strip() else "")).rstrip()
    lignes = sortie.splitlines()
    print("\n".join(lignes[-150:]))
    try:
        res = json.loads(lignes[-1])
    except (ValueError, IndexError):
        res = {}
    if a.dry_run:
        print("\n· simulation : rien n'est écrit, la décision reste « adopté ».")
        sys.exit(r.returncode)
    if r.returncode != 0 or res.get("status") != "injected":
        motif = res.get("reason") or res.get("error") or "; ".join(res.get("issues") or []) or "voir ci-dessus"
        sys.exit(f"\n✗ entité non injectée ({motif}). La décision reste « adopté » : corriger l'hypothèse, "
                 f"annuler la décision, adopter de nouveau.")
    _relancer_localisation_u3ba(sortie)   # U3ba
    st_i = res.get("instance_stats") or {}
    ed.noter_injection_entite(hid, st_i)   # U4ac
    if st_i.get("errors"):   # U3am : instance(s) en erreur = injection partielle
        print(f"\n⚠ entité {res.get('slug')} injectée PARTIELLEMENT — instances : {st_i} : "
              f"relancer « generate_instances.py » pour les scénarios manquants (ou voir ci-dessus).")
    else:
        print(f"\n✓ entité {res.get('slug')} injectée — instances : {st_i or 'voir ci-dessus'}")
    print(f"✓ statut : {ed.statut(hid)}")


def main():
    ap = argparse.ArgumentParser(description="Injecte une seule hypothèse adoptée.")
    ap.add_argument("--id", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--plan", action="store_true", help="liste numérotée de l'étape ④, sans IA")   # PATCH_S27_SAUTER
    ap.add_argument("--sauter", default="", help="numéros de l'étape ④ à écarter dès l'injection")
    ap.add_argument("--inclure", default="", help="numéros ⚠ de l'étape ④ à garder")
    ap.add_argument("--json", action="store_true", help="R3 : avec --plan, liste en JSON pour le GUI")
    a = ap.parse_args()
    hid = a.id.strip()
    if ed.est_entite(hid):   # U3al
        return _injecter_entite(hid, a)
    typ = ed.type_dossier(ed.charger().get(hid))   # U2d : evenement | signal
    nom_queue = "signaux_custom/queue.yaml" if typ == "signal" else "evenements_custom/queue.yaml"
    if a.plan and typ == "signal" and a.json:   # R3
        print(json.dumps({"ok": True, "ops": []}))
        return
    if a.plan and typ == "signal":
        print(f"{hid} est un signal : pas de liste à l'étape ④ (ni carte, ni zones), rien à sauter.")
        return
    if a.plan:
        # PATCH_S30_LISTE_SAUTS : la liste tient compte de « Sauter » / « Inclure » (sans IA).
        _, ops = _plan(hid)
        sauter, inclure = _nombres(a.sauter), _nombres(a.inclure)
        ecartees = _ecartees(ops, sauter, inclure)
        if a.json:   # R3 : liste pour les cases à cocher du GUI
            print(json.dumps({"ok": True, "ops": [
                {"n": o["n"], "sc": o["sc"], "texte": o["texte"], "alerte": str(o.get("alerte") or ""),
                 "deja": str(o.get("alerte") or "").startswith("déjà")} for o in ops]},
                ensure_ascii=False, default=str))
            return
        print(f"Liste de l'étape ④ — {hid} (mêmes numéros ; « Sauter » ici retire aussi faits et acteurs "
              "de l'injection)")
        print(f"Sauter [{', '.join(map(str, sorted(sauter))) or '—'}] · Inclure "
              f"[{', '.join(map(str, sorted(inclure))) or '—'}] : ✓ appliquée, – écartée "
              "(les ⚠ sont écartés par défaut)\n")
        for o in ops:
            al = (f"  {'·' if str(o['alerte']).startswith('déjà') else '⚠'} {o['alerte']}"
                  if o.get("alerte") else "")
            marque = "–" if o["n"] in ecartees else "✓"
            print(f"  {marque} {o['n']:>3}. [{o['sc']}] {o['texte']}{al}")
        inconnus = sorted((sauter | inclure) - {o["n"] for o in ops})
        if inconnus:
            print(f"\n⚠ numéro(s) absent(s) de cette liste : {', '.join(map(str, inconnus))}")
        entrees = [x for x in ed._liste_yaml(ed.QUEUE_PATH, "queue")
                   if x.get("id") == hid and x.get("source") == f"et_si_{hid}"]
        if len(entrees) == 1:
            _, retires = _retirer_sautees(entrees[0], ops, ecartees)
            print("\nRetiré de l'entrée à l'injection : "
                  + (f"{len(retires)} élément(s)" if retires else "rien"))
            for r_ in retires:
                print(f"  − {r_}")
        else:
            print("\n· entrée absente de la queue (pas encore adoptée, ou déjà injectée) : "
                  "retraits non calculés")
        return

    st = ed.statut(hid)
    if st != "adopté, en attente d'injection":
        sys.exit(f"✗ {hid} est « {st} » : seule une hypothèse « adopté, en attente d'injection » "
                 f"peut être injectée ici.")
    entrees = [x for x in ed._liste_yaml(ed._chemin_queue(typ), "queue")
               if x.get("id") == hid and x.get("source") == f"et_si_{hid}"]
    if len(entrees) != 1:
        sys.exit(f"✗ {len(entrees)} entrée(s) adoptée(s) {hid} dans {nom_queue} "
                 f"(attendu : 1). Une entrée écrite à la main s'injecte par le bouton d'injection de la queue.")

    entree, sauter, inclure = entrees[0], _nombres(a.sauter), _nombres(a.inclure)   # PATCH_S27_SAUTER
    if typ == "signal":   # U2d : pas d'étape ④ pour un signal
        ops, ecartees = [], set()
    else:
        _, ops = _plan(hid)
        ecartees = _ecartees(ops, sauter, inclure)
    if ecartees:
        entree, retires = _retirer_sautees(entree, ops, ecartees)
        auto = sorted(ecartees - sauter)
        print(f"Écartées à l'étape ④ : {', '.join(map(str, sorted(ecartees)))}"
              + (f" (dont ⚠ par défaut : {', '.join(map(str, auto))} ; « Inclure » pour les garder)" if auto else "")
              + " — "
              + (f"{len(retires)} élément(s) retiré(s) de l'entrée" if retires else "rien à retirer de l'entrée"))
        for r_ in retires:
            print(f"  − {r_}")
        print()
    script = "inject_custom_signals.py" if typ == "signal" else "inject_custom_events.py"
    cmd = [sys.executable, str(GEN / script),
           "--idea", json.dumps(entree, ensure_ascii=False, default=str)]
    if typ == "signal":
        cmd.append("--json")
    if a.dry_run:
        cmd.append("--dry-run")
    print(("SIMULATION (appels IA réels, rien écrit)" if a.dry_run else "INJECTION") + f" — {hid}\n")
    try:
        r = subprocess.run(cmd, cwd=GEN, capture_output=True, text=True, timeout=TIMEOUT,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        sys.exit(f"✗ délai dépassé ({TIMEOUT} s) : vérifier processed.yaml / needs_review.yaml "
                 f"avant de relancer.")
    sortie = (r.stdout + ("\n" + r.stderr if r.stderr.strip() else "")).rstrip()
    lignes = sortie.splitlines()
    alertes = [l for l in lignes if "⚠" in l]
    print("\n".join(lignes[-150:]))
    if alertes:
        print("\nAlertes de l'injection :\n" + "\n".join(f"  {l.strip()}" for l in alertes))

    if a.dry_run:
        print("\n· simulation : l'entrée reste dans la queue.")
        sys.exit(r.returncode)
    if r.returncode != 0:
        sys.exit(f"\n✗ inject_custom_events.py a échoué (code {r.returncode}) : l'entrée reste dans la "
                 f"queue ; vérifier needs_review.yaml avant de relancer.")
    if typ == "signal":   # U2d : résultat JSON en dernière ligne
        try:
            res = json.loads(lignes[-1])
        except (ValueError, IndexError):
            res = {}
        if res.get("status") != "injected":
            print("\n⚠ signal non injecté en totalité ("
                  f"réussies : {res.get('injected_variables') or 'aucune'}, "
                  f"en échec : {res.get('failed_variables') or 'voir le motif'}"
                  + (f" ; {res['reason']}" if res.get("reason") else "") + "). "
                  "Détail dans signaux_custom/needs_review.yaml.")
    if sauter or inclure:   # PATCH_S27_SAUTER : repris par défaut à l'étape ④
        import appliquer_et_si as ap_
        (ap_.APP_DIR / f"{hid}.sauter.json").write_text(json.dumps(
            {"sauter": sorted(sauter), "inclure": sorted(inclure)}, ensure_ascii=False), encoding="utf-8")
        print(f"✓ « Sauter » / « Inclure » gardés pour l'étape ④ : {sorted(sauter)} / {sorted(inclure)}")
    if ed._retirer_de_queue(hid, typ):
        print(f"\n✓ entrée {hid} retirée de {nom_queue} (sauvegarde queue.yaml.bak_et_si)")
    print(f"✓ statut : {ed.statut(hid)}")


if __name__ == "__main__":
    main()
