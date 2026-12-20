#!/usr/bin/env python3
"""
et_si_statut.py — Ourrassol 2098 (S27, refonte du panneau, 17 octobre 2026)
==========================================================================

État du parcours d'une hypothèse « et si ? » pour le panneau du GUI :
statut (et_si_dossiers.py), simulation, décision, fichier des opérations de la
phase 4, journal d'application, check-list, et l'étape en cours :
    1 tester · 2 décider · 3 injecter · 4 appliquer · 5 à la main · 6 terminé (R4 : --clore, --rouvrir, --manuel)
Lecture seule, aucun appel IA.

USAGE
    python3 generator/et_si_statut.py --id <hypothèse> [--json]
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

GEN = Path(__file__).resolve().parent
VAULT = GEN.parent
sys.path.insert(0, str(GEN))
import et_si_dossiers as ed  # noqa: E402

APP_DIR = GEN / "state" / "et_si_application"
NEED_ACTION = VAULT / "documentation" / "need_action"


def hypothese_modifiee(hid):
    """Même contrôle que simuler_et_si.py --dossiers (empreinte du bloc tel qu'écrit)."""
    try:
        r = subprocess.run([sys.executable, str(GEN / "simuler_et_si.py"), "--dossiers"], cwd=GEN,
                           capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return None
    bloc, dedans = [], False
    for ligne in r.stdout.splitlines():
        if ligne.startswith("- "):
            dedans = ligne.startswith(f"- {hid} :")
        elif dedans:
            bloc.append(ligne)
    return any("hypothèse modifiée" in l for l in bloc)


def _fiche_u3at(hid):   # U3at : fiche lisible de l'hypothèse pour le GUI
    brut = ed.hypothese_brute(hid)
    if not isinstance(brut, dict):
        return None
    fiche = {}
    for k in ("nom", "type", "date", "mode", "categorie", "scenario_ref", "scenarios",
              "role", "etat", "description", "wild_card"):   # R1 : wild_card
        v = brut.get(k)
        if v in (None, "", []):
            continue
        fiche[k] = [str(x) for x in v] if isinstance(v, list) else (v if isinstance(v, (int, float)) else str(v))
    return fiche


def etat(hid, modifiees=None):   # R1 : modifiees précalculées pour la liste
    d = ed.charger().get(hid) or {}
    sim, dec = d.get("simulation") or {}, d.get("decision") or {}
    st = ed.statut(hid, d)
    typ = "entite" if ed.est_entite(hid) else ed.type_dossier(d)   # U2e / U3al
    ops = APP_DIR / f"{hid}.json"
    journal = APP_DIR / f"{hid}.applique.json"
    checklist = NEED_ACTION / f"et_si_{hid}_reste_a_faire.md"
    clos = lire_clos(hid)   # R4
    alertes = []

    applique = None
    if journal.exists():
        try:
            applique = json.loads(journal.read_text(encoding="utf-8")).get("date")
        except (OSError, ValueError):
            applique = "?"

    modifiee = (((hid in modifiees) if modifiees is not None else hypothese_modifiee(hid))
                if sim else False)   # R1
    applique = None
    if journal.exists():
        try:
            applique = json.loads(journal.read_text(encoding="utf-8")).get("date")
        except (OSError, ValueError):
            applique = "?"

    # Étape en cours. Avant l'adoption, une simulation périmée ou partielle renvoie à ① ;
    # après, seule l'alerte reste (la décision doit rester visible pour pouvoir l'annuler).
    if typ == "entite":   # U3al : vérifié à l'ajout, puis ② décider, ③ injecter (6 = terminé)
        etape = 2 if st in ("vérifié", "rejeté") else (3 if st.startswith("adopté") else 6)
    elif not sim:
        etape = 1
    elif st in ("simulé", "rejeté"):
        etape = 1 if (modifiee or not sim.get("complet")) else 2
    elif st == "adopté, en attente d'injection":
        etape = 3
    elif st == "injecté":
        etape = 6 if (typ == "signal" or clos) else (5 if applique else 4)   # U2e ; R4 : close → terminée
    else:
        etape = 3   # injecté partiellement, à revoir, absent de la queue : traiter l'injection
        alertes.append(f"statut « {st} » : voir "
                       + ("signaux_custom" if typ == "signal" else "evenements_custom")
                       + "/needs_review.yaml, ou annuler la décision")

    if sim:
        if modifiee:
            alertes.append("hypothèse modifiée depuis la simulation : la resimuler"
                           + (" (puis annuler la décision et adopter de nouveau)" if etape > 2 else ""))
        if not sim.get("complet") and etape <= 2:
            alertes.append("simulation limitée à " + ", ".join(sim.get("scenarios") or []) +
                           " : relancer sans « Scénario »")
        if not sim.get("passe") and etape <= 2 and typ != "signal":
            alertes.append("simulation sans passe exhaustive : à cocher (avec « Lecture IA ») seulement si "   # U3ag
                           "l'événement doit toucher des fiches existantes ; inutile pour un simple événement d'article")
        if not ops.exists() and etape <= 4 and not applique and not clos and typ != "signal":
            alertes.append("pas de fichier d'opérations (simulation antérieure à v8.19) : la phase 4 "
                           "demandera une nouvelle simulation, ou « Marquer comme appliquée à la main »")

    if typ == "entite" and dec.get("statut") == "adopté" and st != "injecté":   # U3al
        brut = ed.hypothese_brute(hid)
        if brut is not None and dec.get("empreinte") != ed.empreinte_hypothese(brut):
            alertes.append("hypothèse modifiée depuis l'adoption : annuler la décision, "
                           "puis adopter de nouveau")
    rapport = sim.get("rapport")
    if not rapport and (NEED_ACTION / f"et_si_{hid}.md").exists():
        rapport = f"documentation/need_action/et_si_{hid}.md"
    return {
        "id": hid, "type": typ, "statut": st, "etape": etape, "alertes": alertes,
        "hypothese": _fiche_u3at(hid),
        "simulation": {"date": sim.get("date"), "version": sim.get("version"),
                       "complet": sim.get("complet"), "passe": sim.get("passe"),
                       "rapport": rapport} if sim else None,
        "decision": {"statut": dec.get("statut"), "date": dec.get("date"), "motif": dec.get("motif"),
                     "portee": (dec.get("entree") or {}).get("portee"),
                     "intensite": (dec.get("entree") or {}).get("intensite")} if dec else None,
        "operations": ops.exists(),
        "applique": applique,
        "checklist": f"documentation/need_action/{checklist.name}" if checklist.exists() else None,
        "clos": clos,   # R4
    }


def modifiees_toutes():   # R1 : un seul appel à --dossiers pour toute la liste
    try:
        r = subprocess.run([sys.executable, str(GEN / "simuler_et_si.py"), "--dossiers"], cwd=GEN,
                           capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return set()
    out, courant = set(), None
    for ligne in r.stdout.splitlines():
        if ligne.startswith("- "):
            courant = ligne[2:].split(" :", 1)[0].strip()
        elif courant and "hypothèse modifiée" in ligne:
            out.add(courant)
    return out


def etat_tous():   # R1 : liste de l'écran « Et si ? » (lecture seule, aucun appel IA)
    from concurrent.futures import ThreadPoolExecutor   # R1b : --lister et --dossiers en parallèle
    with ThreadPoolExecutor(max_workers=1) as pool:
        f_modifiees = pool.submit(modifiees_toutes)
        r = subprocess.run([sys.executable, str(GEN / "simuler_et_si.py"), "--lister", "--json"], cwd=GEN,
                           capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    modifiees_pretes = f_modifiees.result()
    try:
        hyps = json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"ok": False, "error": (r.stderr or r.stdout or "liste illisible").strip()[-500:]}
    modifiees = modifiees_pretes
    out = []
    for h in hyps:
        hid = str(h.get("id") or "").strip()
        if not hid:
            continue
        try:
            e = etat(hid, modifiees)
        except Exception as ex:  # noqa: BLE001 -- une hypothèse illisible ne casse pas la liste
            e = {"type": h.get("type") or "evenement", "statut": "?", "etape": 0,
                 "alertes": [f"état illisible : {ex}"], "hypothese": None}
        fiche = e.get("hypothese") or {}
        out.append({"id": hid, "nom": fiche.get("nom") or h.get("nom") or hid, "type": e.get("type"),
                    "date": h.get("date", fiche.get("date")), "wild_card": bool(h.get("wild_card")),
                    "scenarios": fiche.get("scenarios"), "statut": e.get("statut"), "etape": e.get("etape"),
                    "invalide": bool(h.get("erreurs")), "alertes": len(e.get("alertes") or []),
                    "etat": e})   # R1b : nom lu dans la fiche ; état complet (clic sans attente)
    return {"ok": True, "hypotheses": out}


# R4 : clôture d'une hypothèse (événement) — state/et_si_application/<id>.clos.json
def lire_clos(hid):
    f = APP_DIR / f"{hid}.clos.json"
    if not f.exists():
        return None
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    return {"date": d.get("date"), "manuel": bool(d.get("manuel"))}


def clore(hid, action):
    """clore : après ⑤ ; manuel : à ④ sans fichier d'opérations ; rouvrir : retire la clôture."""
    from datetime import datetime
    f = APP_DIR / f"{hid}.clos.json"
    if action == "rouvrir":
        if not f.exists():
            print(f"· {hid} n'est pas close")
            return 0
        f.unlink()
        print(f"✓ {hid} rouverte")
        return 0
    e = etat(hid)
    if e["type"] != "evenement":
        print(f"✗ {hid} : seule une hypothèse d'événement se clôt (type {e['type']})")
        return 1
    if e.get("clos"):
        print(f"· {hid} est déjà close")
        return 0
    if action == "clore" and e["etape"] != 5:
        print(f"✗ {hid} : étape {e['etape']}, la clôture se fait à l'étape ⑤")
        return 1
    if action == "manuel" and (e["etape"] != 4 or e["operations"]):
        print(f"✗ {hid} : « appliquée à la main » sert à l'étape ④ sans fichier d'opérations")
        return 1
    APP_DIR.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"date": datetime.now().isoformat(timespec="minutes"),
                             "manuel": action == "manuel"}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ {hid} close" + (" (appliquée à la main)" if action == "manuel" else "")
          + f" : {f.relative_to(VAULT)}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="État du parcours d'une hypothèse (lecture seule).")
    ap.add_argument("--id")
    ap.add_argument("--tous", action="store_true", help="R1 : toutes les hypothèses (liste du GUI)")
    ap.add_argument("--json", action="store_true")
    for opt in ("clore", "rouvrir", "manuel"):   # R4
        ap.add_argument(f"--{opt}", action="store_true")
    a = ap.parse_args()
    if a.tous:   # R1
        print(json.dumps(etat_tous(), ensure_ascii=False))
        return
    if not (a.id or "").strip():
        ap.error("--id ou --tous requis")
    for opt in ("clore", "rouvrir", "manuel"):   # R4
        if getattr(a, opt):
            sys.exit(clore(a.id.strip(), opt))
    e = etat(a.id.strip())
    if a.json:
        print(json.dumps(e, ensure_ascii=False))
        return
    print(f"{e['id']} : {e['statut']} — étape {e['etape']}")
    for x in e["alertes"]:
        print(f"  ⚠ {x}")


if __name__ == "__main__":
    main()
