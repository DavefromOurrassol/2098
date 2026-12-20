#!/usr/bin/env python3
"""
patch_r5b_panneau_etsi.py — Ourrassol 2098 (20 décembre 2026)

Refonte du panneau « Et si ? », patch R5b :
  - lot d'entités : une case devant chaque entité à adopter ou injecter dans la liste ; un bandeau
    « N entité(s) cochée(s) » → « Adopter et injecter » (second clic), l'une après l'autre (mêmes
    routes que l'ancien lot), « Arrêter après l'entité en cours » ; résumé dans « Résultat »,
    détail dans « Journal complet » ;
  - l'entrée « Simulateur (ancien panneau) » quitte le menu (le script reste, l'écran l'utilise) ;
  - veille : le message de suite renvoie à l'écran « Et si ? » ;
  - boutons désactivés du volet « Nouvelle hypothèse » grisés.
Fichiers : gui/templates/index.html, gui/static/app.js (aucun fichier Python).

Usage (depuis la racine du vault) :
    python3 generator/patch_r5b_panneau_etsi.py            # aperçu
    python3 generator/patch_r5b_panneau_etsi.py --apply    # écrit (.bak_r5b)
Après --apply : relancer Flask entièrement (index.html change), puis Cmd-Maj-R.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARQUES = {"gui/templates/index.html": ".etsi-lot-case", "gui/static/app.js": "function _etsiLotLancer("}
PATCHS = json.loads(r'''{"gui/static/app.js": [["remplacer", "      b.addEventListener(\"click\", () => _etsiChoisir(h.id));\n      zl.appendChild(b);\n", "      b.addEventListener(\"click\", () => _etsiChoisir(h.id));\n      if (_etsiLotEligible(h)) { zl.appendChild(_etsiLotLigne(h, b)); return; }   // R5b\n      zl.appendChild(b);\n"], ["remplacer", "  const zl = document.getElementById(\"etsi-liste-items\");\n  zl.innerHTML = \"\";\n  const visibles", "  const zl = document.getElementById(\"etsi-liste-items\");\n  zl.innerHTML = \"\";\n  _etsiLotBarre(zl);   // R5b\n  const visibles"], ["remplacer", "    _navScriptsU3ap(['simuler_et_si']).forEach(e => {   // R1 : l'ancien panneau reste accessible\n      const l = e.querySelector('.label');\n      if (l) l.textContent = 'Simulateur (ancien panneau)';\n      nav.appendChild(e);\n    });\n", "    // R5b : l'ancien panneau (Simulateur) quitte le menu ; l'\u00e9cran \u00ab Et si ? \u00bb fait tout le parcours.\n"], ["remplacer", "Suite : onglet \u00ab Et si ? \u00bb, mode Simuler \u2192 D\u00e9cider \u2192 Injecter.", "Suite : \u00e9cran \u00ab Et si ? \u00bb (menu Ajouter au monde), \u2460 Tester \u2192 \u2461 D\u00e9cider \u2192 \u2462 Injecter."], [null, "\n// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// R5b (20 d\u00e9cembre 2026) : lot d'entit\u00e9s par cases dans la liste (adopter + injecter,\n// l'une apr\u00e8s l'autre, m\u00eames routes que l'ancien lot) ; l'ancien panneau quitte le menu.\n// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\nETSI.lot = new Set();   // ids coch\u00e9s\nETSI.lotRun = null;     // lot en cours\n\nfunction _etsiLotEligible(h) {\n  return _etsiType(h.type) === \"entite\"\n    && (h.statut === \"v\u00e9rifi\u00e9\" || h.statut === \"adopt\u00e9, en attente d'injection\");\n}\n\nfunction _etsiLotLigne(h, b) {\n  const c = _el(\"input\", { type: \"checkbox\", class: \"etsi-lot-case\", title: \"Cocher pour le lot (adopter + injecter)\",\n                           disabled: !!(ETSI.lotRun || ETSI.enCours) });\n  c.checked = ETSI.lot.has(h.id);\n  c.addEventListener(\"change\", () => {\n    if (c.checked) ETSI.lot.add(h.id); else ETSI.lot.delete(h.id);\n    _etsiRendreListe();\n  });\n  return _el(\"div\", { class: \"etsi-item-ligne\" }, c, b);\n}\n\nfunction _etsiLotBarre(zl) {\n  const run = ETSI.lotRun;\n  [...ETSI.lot].forEach(id => {\n    const h = ETSI.liste.find(x => x.id === id);\n    if (!h || !_etsiLotEligible(h)) ETSI.lot.delete(id);\n  });\n  if (!run && !ETSI.lot.size) {\n    const n = ETSI.liste.filter(_etsiLotEligible).length;\n    if (n) zl.append(_el(\"div\", { class: \"etsi-lot-aide\", text: `\ud83d\udce6 ${n} entit\u00e9(s) \u00e0 adopter et injecter : coche-les pour les traiter en lot.` }));\n    return;\n  }\n  const d = _el(\"div\", { class: \"etsi-lot\" });\n  if (run) {\n    const stop = _el(\"button\", { type: \"button\", class: \"etsi-btn\", text: run.arret ? \"Arr\u00eat demand\u00e9\u2026\" : \"Arr\u00eater apr\u00e8s l'entit\u00e9 en cours\",\n                                 disabled: run.arret });\n    stop.addEventListener(\"click\", () => { run.arret = true; _etsiRendreListe(); _etsiLotResume(); });\n    d.append(_el(\"b\", { text: `\u23f3 Lot : entit\u00e9 ${run.i} sur ${run.n}` }), _el(\"span\", { class: \"etsi-muted\", text: run.nom || \"\" }), stop);\n  } else {\n    const go = _el(\"button\", { type: \"button\", class: \"etsi-btn etsi-btn-p\", text: \"Adopter et injecter\",\n                               disabled: !!ETSI.enCours });\n    go.addEventListener(\"click\", () => { if (armer2(go, `Confirmer (${ETSI.lot.size} \u00d7 appels IA) ?`)) _etsiLotLancer(); });\n    const aucun = _el(\"button\", { type: \"button\", class: \"etsi-lien\", text: \"Tout d\u00e9cocher\" });\n    aucun.addEventListener(\"click\", () => { ETSI.lot.clear(); _etsiRendreListe(); });\n    const tout = _el(\"button\", { type: \"button\", class: \"etsi-lien\", text: \"Tout cocher\" });\n    tout.addEventListener(\"click\", () => { ETSI.liste.filter(_etsiLotEligible).forEach(h => ETSI.lot.add(h.id)); _etsiRendreListe(); });\n    d.append(_el(\"b\", { text: `\ud83d\udce6 ${ETSI.lot.size} entit\u00e9(s) coch\u00e9e(s)` }),\n             _el(\"span\", { class: \"etsi-muted\", text: \"Adoption puis injection r\u00e9elle, l'une apr\u00e8s l'autre (appels IA, \u2248 6 \u00e0 8 min chacune). Garde la page ouverte.\" }),\n             _el(\"div\", { class: \"etsi-actions\" }, go, tout, aucun));\n  }\n  zl.append(d);\n}\n\nfunction _etsiLotResume(fini) {\n  const z = document.getElementById(\"etsi-resume\");\n  const run = ETSI.lotRun;\n  if (!z || !run) return;\n  const s = Math.round((Date.now() - run.t0) / 1000);\n  const duree = s >= 60 ? `${Math.floor(s / 60)} min ${s % 60} s` : `${s} s`;\n  const tete = fini\n    ? `<div class=\"etsi-res ${run.aVoir ? \"etsi-res-err\" : \"etsi-res-ok\"}\">${run.aVoir ? \"\u26a0\" : \"\u2713\"} <b>Lot d'entit\u00e9s</b> \u2014 ${run.ok} inject\u00e9e(s), ${run.aVoir} \u00e0 voir (${duree})${run.arret ? \" \u00b7 arr\u00eat\u00e9 \u00e0 ta demande\" : \"\"}</div>`\n    : `<div class=\"etsi-res etsi-res-encours\">\u23f3 <b>Lot d'entit\u00e9s</b> : ${run.i} sur ${run.n}, ${duree}<br>\n        <span class=\"etsi-muted\">${_etsiEsc(run.nom || \"\")}${run.etape ? ` \u2014 ${_etsiEsc(run.etape)}` : \"\"}${run.arret ? \" \u00b7 arr\u00eat apr\u00e8s celle-ci\" : \"\"}</span></div>`;\n  z.innerHTML = tete + (run.res.length ? `<div class=\"etsi-res-lignes\">${run.res.map(r =>\n    `<div class=\"${r.ok ? \"etsi5-ok\" : \"etsi5-avoir\"}\">${_etsiEsc(r.texte)}</div>`).join(\"\")}</div>` : \"\");\n}\n\nasync function _etsiLotLancer() {\n  if (ETSI.enCours || ETSI.lotRun) return;\n  const choix = ETSI.liste.filter(h => ETSI.lot.has(h.id) && _etsiLotEligible(h));\n  if (!choix.length) return;\n  const run = ETSI.lotRun = { i: 0, n: choix.length, arret: false, res: [], ok: 0, aVoir: 0, t0: Date.now(), nom: \"\", etape: \"\" };\n  ETSI.enCours = { hid: null, libelle: \"Lot d'entit\u00e9s\", t0: run.t0, lignes: [], alertes: [], runId: null, lot: true };\n  const journal = document.getElementById(\"etsi-journal\");\n  journal.textContent = `$ Lot d'entit\u00e9s : ${choix.map(h => h.id).join(\", \")}\\n`;\n  _etsiOnglet(\"resume\");\n  const minuteur = setInterval(() => _etsiLotResume(), 5000);\n  if (ETSI.etatCourant) _etsiRendreCentre(ETSI.etatCourant);   // boutons gris\u00e9s\n  for (const h of choix) {\n    if (run.arret) break;\n    run.i++;\n    run.nom = h.nom;\n    _etsiRendreListe();\n    if (h.statut === \"v\u00e9rifi\u00e9\") {\n      run.etape = \"adoption\";\n      _etsiLotResume();\n      const a = await _etsiPost(\"/api/et_si/decider/adopter\", { id: h.id });\n      journal.textContent += `\\n\u2500\u2500 ${h.nom} : adoption\\n${a.sortie || a.error || \"\"}\\n`;\n      if (!a.ok) {\n        run.aVoir++;\n        run.res.push({ ok: false, texte: `\u2717 ${h.nom} : adoption refus\u00e9e \u2014 ${(a.sortie || a.error || \"\").split(\"\\n\").filter(x => x.trim()).slice(-1)[0] || \"?\"}` });\n        continue;\n      }\n    }\n    run.etape = \"injection (plusieurs minutes)\";\n    _etsiLotResume();\n    const r = await _etsiPost(\"/api/et_si/injecter/injecter\", { id: h.id });\n    const sortie = String(r.sortie || r.error || \"\");\n    journal.textContent += `\\n\u2500\u2500 ${h.nom} : injection\\n${sortie}\\n`;\n    const lignes = sortie.split(\"\\n\").filter(x => x.trim());\n    const avert = lignes.filter(x => x.trim().startsWith(\"\u26a0\") && !/zone corrig\u00e9e|AVERTISSEMENTS|nouvelle tentative/.test(x));\n    if (r.ok && /statut : inject\u00e9/.test(sortie)) {\n      run.ok++;\n      ETSI.lot.delete(h.id);\n      if (avert.length) run.aVoir++;\n      run.res.push({ ok: !avert.length, texte: avert.length ? `\u2713 ${h.nom} inject\u00e9e, \u00e0 voir : ${avert.join(\" ; \")}` : `\u2713 ${h.nom} inject\u00e9e` });\n    } else {\n      run.aVoir++;\n      run.res.push({ ok: false, texte: `\u2717 ${h.nom} non inject\u00e9e (la d\u00e9cision reste \u00ab adopt\u00e9 \u00bb) \u2014 ${lignes.slice(-1)[0] || \"?\"}` });\n    }\n  }\n  clearInterval(minuteur);\n  _etsiLotResume(true);\n  ETSI.lotRun = null;\n  ETSI.enCours = null;\n  await loadEtSi(true);\n  if (ETSI.etatCourant) _etsiRendreCentre(ETSI.etatCourant);\n}\n"]], "gui/templates/index.html": [["remplacer", "    #etsi-centre .yaml-panel { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 10px 14px; }\n", "    #etsi-centre .yaml-panel { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 10px 14px; }\n    #etsi-centre .yaml-btn:disabled { opacity: .45; cursor: not-allowed; }\n    /* R5b : lot d'entit\u00e9s */\n    .etsi-item-ligne { display: flex; gap: 6px; align-items: flex-start; }\n    .etsi-item-ligne .etsi-item { flex: 1; min-width: 0; }\n    .etsi-lot-case { margin-top: 12px; flex: 0 0 auto; }\n    .etsi-lot { display: flex; flex-direction: column; gap: 6px; padding: 9px 11px; margin: 0 0 8px; border: 2px solid #21633d; border-radius: 7px; background: #f1f8f4; font-size: 12px; }\n    .etsi-lot-aide { font-size: 11px; color: #5f6873; margin: 0 0 8px; }\n"]]}''')



def node_ok(chemin):
    try:
        r = subprocess.run(["node", "--check", str(chemin)], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.returncode == 0, (r.stderr or "").strip()[-300:]


def main():
    apply = "--apply" in sys.argv
    nouveaux = {}
    for rel, ops in PATCHS.items():
        p = Path(rel)
        if not p.exists():
            sys.exit(f"✗ {rel} introuvable : lancer depuis la racine du vault. Rien n'est écrit.")
        texte = p.read_text(encoding="utf-8")
        if MARQUES[rel] in texte:
            sys.exit(f"✗ {rel} : patch déjà appliqué. Rien n'est écrit.")
        for n, op in enumerate(ops, 1):
            if op[0] is None:   # ajout en fin de fichier
                texte = texte.rstrip("\n") + "\n" + op[1]
                continue
            if op[0] == "remplacer":
                c = texte.count(op[1])
                if c != 1:
                    sys.exit(f"✗ {rel}, modification {n} : texte d'origine trouvé {c} fois (attendu 1). "
                             "R1 à R5a sont-ils appliqués ? Rien n'est écrit.")
                texte = texte.replace(op[1], op[2])
            else:   # « entre » : remplace de op[1] (inclus) jusqu'à op[2] (exclu)
                a, b = texte.count(op[1]), texte.count(op[2])
                if a != 1 or b != 1:
                    sys.exit(f"✗ {rel}, modification {n} : bornes trouvées {a} et {b} fois (attendu 1). "
                             "Rien n'est écrit.")
                i, j = texte.index(op[1]), texte.index(op[2])
                if j <= i:
                    sys.exit(f"✗ {rel}, modification {n} : bornes dans le mauvais ordre. Rien n'est écrit.")
                texte = texte[:i] + op[3] + texte[j:]
        nouveaux[rel] = texte
        print(f"✓ {rel} : {len(ops)} modification(s) prête(s)")


    with tempfile.TemporaryDirectory() as tmp:
        orig, neuf = Path(tmp, "orig.js"), Path(tmp, "neuf.js")
        orig.write_text(Path("gui/static/app.js").read_text(encoding="utf-8"), encoding="utf-8")
        neuf.write_text(nouveaux["gui/static/app.js"], encoding="utf-8")
        r0 = node_ok(orig)
        if r0 is None:
            print("· node absent : contrôle de syntaxe de app.js sauté")
        elif not r0[0]:
            print("· node trop ancien (app.js d'origine refusé aussi) : contrôle de syntaxe sauté")
        else:
            r1 = node_ok(neuf)
            if not r1[0]:
                sys.exit(f"✗ app.js modifié refusé par node : {r1[1]}. Rien n'est écrit.")
            print("✓ app.js modifié accepté par node")

    if not apply:
        print("\nAperçu seulement. Relancer avec --apply pour écrire.")
        return
    for rel, texte in nouveaux.items():
        p = Path(rel)
        shutil.copy2(p, p.with_name(p.name + ".bak_r5b"))
        p.write_text(texte, encoding="utf-8")
    print("\n✓ écrit : " + ", ".join(nouveaux))
    print("  À faire : relancer Flask entièrement, puis Cmd-Maj-R.")


if __name__ == "__main__":
    main()
