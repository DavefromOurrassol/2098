#!/usr/bin/env python3
"""
patch_r3_panneau_etsi.py — Ourrassol 2098 (20 décembre 2026)

Refonte du panneau « Et si ? », patch R3 : étapes ② ③ ④ dans leurs cartes.
  - ② Décider : portée et intensité (événement ; intensité obligatoire), « Aperçu de l'adoption »,
    « Adopter », motif + « Rejeter » ; « Annuler la décision » sur la carte ② faite (tant que
    l'hypothèse n'est pas injectée) et « Annuler le rejet » ;
  - ③ Injecter : pour un événement, la liste de l'étape ④ en CASES À COCHER (les ⚠ décochées par
    défaut, « déjà appliqué » grisé) à la place des champs Sauter / Inclure ; « Vérifier la liste »
    (sans IA), « Essai à blanc » et « Injecter » (payants, second clic) ;
  - ④ Appliquer : « Aperçu de l'application » puis « Appliquer » (second clic) ; reprend les cases ③ ;
  - un aperçu ouvre « Journal complet » à la fin ; une action qui écrit relit l'état.
Mêmes scripts qu'avant (simuler_et_si.py --adopter…, et_si_injecter.py, appliquer_et_si.py).

Fichiers : generator/et_si_injecter.py (--plan --json), gui/app.py (action « plan »),
gui/templates/index.html, gui/static/app.js.

Usage (depuis la racine du vault) :
    python3 generator/patch_r3_panneau_etsi.py            # aperçu
    python3 generator/patch_r3_panneau_etsi.py --apply    # écrit (.bak_r3)
Après --apply : relancer Flask entièrement (app.py change), puis Cmd-Maj-R.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARQUES = {"generator/et_si_injecter.py": "R3 : avec --plan", "gui/app.py": "R3 : plan",
           "gui/templates/index.html": ".etsi-plan-ligne", "gui/static/app.js": "function _etsiCarteEtape("}
PATCHS = json.loads(r'''{
 "generator/et_si_injecter.py": [
  [
   "remplacer",
   "    ap.add_argument(\"--inclure\", default=\"\", help=\"num\u00e9ros \u26a0 de l'\u00e9tape \u2463 \u00e0 garder\")\n",
   "    ap.add_argument(\"--inclure\", default=\"\", help=\"num\u00e9ros \u26a0 de l'\u00e9tape \u2463 \u00e0 garder\")\n    ap.add_argument(\"--json\", action=\"store_true\", help=\"R3 : avec --plan, liste en JSON pour le GUI\")\n"
  ],
  [
   "remplacer",
   "        ecartees = _ecartees(ops, sauter, inclure)\n        print(f\"Liste de l'\u00e9tape \u2463",
   "        ecartees = _ecartees(ops, sauter, inclure)\n        if a.json:   # R3 : liste pour les cases \u00e0 cocher du GUI\n            print(json.dumps({\"ok\": True, \"ops\": [\n                {\"n\": o[\"n\"], \"sc\": o[\"sc\"], \"texte\": o[\"texte\"], \"alerte\": str(o.get(\"alerte\") or \"\"),\n                 \"deja\": str(o.get(\"alerte\") or \"\").startswith(\"d\u00e9j\u00e0\")} for o in ops]},\n                ensure_ascii=False, default=str))\n            return\n        print(f\"Liste de l'\u00e9tape \u2463"
  ],
  [
   "remplacer",
   "    if a.plan and typ == \"signal\":\n",
   "    if a.plan and typ == \"signal\" and a.json:   # R3\n        print(json.dumps({\"ok\": True, \"ops\": []}))\n        return\n    if a.plan and typ == \"signal\":\n"
  ],
  [
   "remplacer",
   "    if a.plan:\n        print(f\"{hid} est une entit\u00e9",
   "    if a.plan and getattr(a, \"json\", False):   # R3\n        print(json.dumps({\"ok\": True, \"ops\": []}))\n        return\n    if a.plan:\n        print(f\"{hid} est une entit\u00e9"
  ]
 ],
 "gui/app.py": [
  [
   "remplacer",
   "    if action not in (\"apercu\", \"injecter\", \"liste\"):   # PATCH_S27_GUI_SAUTER",
   "    if action not in (\"apercu\", \"injecter\", \"liste\", \"plan\"):   # PATCH_S27_GUI_SAUTER ; R3 : plan"
  ],
  [
   "remplacer",
   "    if action == \"liste\":\n        cmd.append(\"--plan\")\n    elif action == \"apercu\":",
   "    if action == \"liste\":\n        cmd.append(\"--plan\")\n    elif action == \"plan\":   # R3 : liste en JSON pour les cases \u00e0 cocher\n        cmd += [\"--plan\", \"--json\"]\n    elif action == \"apercu\":"
  ]
 ],
 "gui/templates/index.html": [
  [
   "remplacer",
   "    .etsi-res-lignes { margin: 0; font-size: 11px; white-space: pre-wrap; word-break: break-word; color: #444; }",
   "    .etsi-res-lignes { margin: 0; font-size: 11px; white-space: pre-wrap; word-break: break-word; color: #444; }\n    /* R3 : cartes \u2461 \u2462 \u2463 */\n    .etsi-label select { display: block; margin-top: 4px; padding: 5px 8px; border: 1px solid #c9ced6; border-radius: 5px; font: inherit; font-size: 12px; background: #fff; }\n    .etsi-actions .etsi-label input { width: 200px; }\n    .etsi-sep { width: 1px; align-self: stretch; background: #dde1e6; }\n    .etsi-lien { font: inherit; font-size: 12px; background: none; border: none; color: #2a52a8; text-decoration: underline; cursor: pointer; padding: 0; margin-left: auto; }\n    .etsi-lien:disabled { color: #9aa3ad; cursor: not-allowed; }\n    .etsi-plan { border: 1px solid #e5e7eb; border-radius: 6px; max-height: 360px; overflow-y: auto; }\n    .etsi-plan-ligne { display: flex; gap: 10px; align-items: flex-start; padding: 7px 10px; font-size: 12px; border-top: 1px solid #eef0f2; line-height: 1.45; }\n    .etsi-plan-ligne:first-child { border-top: none; }\n    .etsi-plan-ligne input { margin-top: 2px; }\n    .etsi-plan-l-alerte { background: #fffaf2; }\n    .etsi-plan-alerte { color: #8a4b0f; }\n    .etsi-plan-deja { color: #6b7280; }"
  ]
 ],
 "gui/static/app.js": [
  [
   "entre",
   "function _etsiRendreCentre(e) {",
   "function _etsiCarteSimuler(",
   "function _etsiRendreCentre(e) {   // R2 : \u2460 dans sa carte ; R3 : \u2461 \u2462 \u2463 dans leurs cartes\n  ETSI.etatCourant = e;\n  const zc = document.getElementById(\"etsi-centre\");\n  const t = _etsiType(e.type);\n  const f = e.hypothese || {};\n  const h = ETSI.liste.find(x => x.id === e.id) || {};\n  const wc = f.wild_card === true || h.wild_card;\n  const noms = ETSI_ETAPES[t];\n  const rejete = e.statut === \"rejet\u00e9\";\n  const etape = e.etape === 6 ? noms.length + 1 : (e.etape || 1);\n  const refaire = ETSI.refaire === e.id && t !== \"entite\" && etape <= 2;\n  const occupe = !!ETSI.enCours;\n  const pills = [`<span class=\"etsi-pill ${ETSI_TYPES[t][1]}\">${ETSI_TYPES[t][0]}</span>`];\n  if (f.mode) pills.push(`<span class=\"etsi-pill etsi-pill-neutre\">${_etsiEsc(f.mode)}</span>`);\n  if (wc) pills.push('<span class=\"etsi-pill etsi-pill-wc\">\u26a1 wild card</span>');\n  if (f.categorie) pills.push(`<span class=\"etsi-pill etsi-pill-neutre\">${_etsiEsc(f.categorie)}</span>`);\n  const sc = Array.isArray(f.scenarios) ? f.scenarios.join(\", \") : (f.scenarios || \"\");\n  const meta = [t === \"entite\" ? (f.date ? `n\u00e9e en ${f.date}` : \"\") : (f.date ?? \"\"),\n                f.scenario_ref ? `r\u00e9f\u00e9rence : ${f.scenario_ref}` : \"\", sc ? `sc\u00e9narios : ${sc}` : \"\",\n                `statut : ${e.statut}`].filter(Boolean).join(\" \u00b7 \");\n\n  let html = `<div class=\"etsi-tete\"><div class=\"etsi-tete-ligne\">${pills.join(\"\")}\n      <span class=\"etsi-meta\">${_etsiEsc(meta)}</span></div>\n    <h2 class=\"etsi-titre\">${_etsiEsc(f.nom || e.id)}</h2>\n    ${f.description ? `<p class=\"etsi-desc\">${_etsiEsc(f.description)}</p>` : \"\"}\n    ${f.role ? `<p class=\"etsi-desc\"><b>R\u00f4le</b> : ${_etsiEsc(f.role)}${f.etat ? ` \u00b7 <b>\u00c9tat</b> : ${_etsiEsc(f.etat)}` : \"\"}</p>` : \"\"}\n  </div>`;\n  if ((e.alertes || []).length) {\n    html += `<div class=\"etsi-alertes\">${e.alertes.map(a => `\u26a0 ${_etsiEsc(a)}`).join(\"<br>\")}</div>`;\n  }\n  html += '<nav class=\"etsi-frise\" aria-label=\"\u00c9tapes\">' + noms.map((n, i) => {\n    const k = i + 1;\n    const cls = rejete && k === 2 ? \"rejete\" : (k < etape ? \"fait\" : (k === etape ? \"encours\" : \"avenir\"));\n    const marque = cls === \"fait\" ? \"\u2713 \" : (cls === \"rejete\" ? \"\u2717 \" : \"\");\n    return `<span class=\"etsi-frise-${cls}\">${marque}${ETSI_NUM[i]} ${n}</span>`;\n  }).join('<span class=\"etsi-frise-sep\">\u2014</span>') + \"</nav>\";\n\n  noms.forEach((n, i) => {\n    const k = i + 1;\n    if (k === 1 && t !== \"entite\" && (refaire || (k === etape && !rejete))) {\n      html += _etsiCarteSimuler(e, t, n, wc, refaire);\n      return;\n    }\n    if (rejete && k === 2) {\n      const d = e.decision || {};\n      html += `<div class=\"etsi-carte etsi-carte-rejete\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span class=\"etsi-muted\">Rejet\u00e9e${d.date ? ` le ${_etsiEsc(_etsiDate(d.date))}` : \"\"}${d.motif ? ` : ${_etsiEsc(d.motif)}` : \"\"}</span>\n        <button type=\"button\" class=\"etsi-lien\" data-annuler=\"1\" ${occupe ? \"disabled\" : \"\"}>Annuler le rejet</button></div>`;\n      return;\n    }\n    if (k < etape) {\n      const refaireLien = (k === 1 && t !== \"entite\" && etape <= 2 && !occupe)\n        ? ' \u00b7 <a href=\"#\" data-refaire=\"1\">Refaire la simulation</a>' : \"\";\n      const annuler = (k === 2 && e.statut === \"adopt\u00e9, en attente d'injection\")\n        ? `<button type=\"button\" class=\"etsi-lien\" data-annuler=\"1\" ${occupe ? \"disabled\" : \"\"}>Annuler la d\u00e9cision</button>` : \"\";\n      html += `<div class=\"etsi-carte etsi-carte-fait\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span class=\"etsi-muted\">${_etsiResumeFait(e, t, k)}${refaireLien}</span>${annuler}</div>`;\n    } else if (k === etape && !rejete) {\n      html += _etsiCarteEtape(e, t, k, n, wc, occupe);\n    } else {\n      html += `<div class=\"etsi-carte etsi-carte-avenir\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span>${_etsiEsc(ETSI_A_VENIR[t][i] || \"\")}</span></div>`;\n    }\n  });\n  if (e.etape === 6) html += '<div class=\"etsi-fini\">\u2713 Parcours termin\u00e9.</div>';\n  zc.innerHTML = html;\n  zc.querySelectorAll(\"[data-obsidian]\").forEach(a => a.addEventListener(\"click\", (ev) => {\n    ev.preventDefault();\n    _panneauOuvrirDansObsidian(a.dataset.obsidian);\n  }));\n  const b = document.getElementById(\"etsi-ancien\");\n  if (b) b.addEventListener(\"click\", () => _etsiAncienPanneau(e.id));\n  const r = zc.querySelector(\"[data-refaire]\");\n  if (r) r.addEventListener(\"click\", (ev) => { ev.preventDefault(); ETSI.refaire = e.id; _etsiRendreCentre(e); });\n  const ann = zc.querySelector(\"[data-annuler]\");\n  if (ann) ann.addEventListener(\"click\", () => {\n    if (!armer2(ann, \"Confirmer l'annulation ?\")) return;\n    _etsiAppel(e.id, \"\u2461 Annuler la d\u00e9cision\", \"/api/et_si/decider/annuler\", { id: e.id });\n  });\n  _etsiCablerSimuler(e, t, wc);\n  _etsiCablerEtape(e, t, wc);\n}\n\n// \u2500\u2500 R3 : cartes \u2461 D\u00e9cider, \u2462 Injecter, \u2463 Appliquer \u2500\u2500\nETSI.plans = {};   // hid -> op\u00e9rations de l'\u00e9tape \u2463\nETSI.choix = {};   // hid -> {num\u00e9ro: coch\u00e9}\nconst ETSI_PORTEES = [\"locale\", \"regionale\", \"continentale\", \"globale\"];\nconst ETSI_INTENSITES = [\"faible\", \"mod\u00e9r\u00e9e\", \"forte\", \"majeure\"];\n\nfunction _etsiCarteEtape(e, t, k, nom, wc, occupe) {\n  const dis = occupe ? \"disabled\" : \"\";\n  const tete = (cout) => `<div class=\"etsi-carte-tete\"><b>${ETSI_NUM[k - 1]} ${_etsiEsc(nom)}</b>\n      <span class=\"etsi-pill etsi-pill-encours\">en cours</span><span class=\"etsi-muted\">${cout}</span></div>`;\n  const attente = occupe ? '<span class=\"etsi-muted\">Une action est en cours : attendre sa fin.</span>' : \"\";\n  if (k === 2) {\n    const choixEv = t === \"evenement\" ? `\n      <div class=\"etsi-actions\">\n        <label class=\"etsi-label\">Port\u00e9e\n          <select id=\"etsi-portee\"><option value=\"\">celle de la simulation</option>\n            ${ETSI_PORTEES.map(p => `<option value=\"${p}\">${p}</option>`).join(\"\")}</select></label>\n        <label class=\"etsi-label\">Intensit\u00e9\n          <select id=\"etsi-intensite\"><option value=\"\">\u2014 \u00e0 choisir \u2014</option>\n            ${ETSI_INTENSITES.map(p => `<option value=\"${p}\">${p}</option>`).join(\"\")}</select></label>\n      </div>\n      <p class=\"etsi-muted\">L'intensit\u00e9 est obligatoire. Pour un \u00e9v\u00e9nement d'un seul sc\u00e9nario, choisis aussi la port\u00e9e.</p>` : \"\";\n    return `<section class=\"etsi-carte etsi-carte-encours\">${tete(\"gratuit \u00b7 \u00ab Adopter \u00bb met l'hypoth\u00e8se en attente d'injection\")}\n      ${choixEv}\n      <div class=\"etsi-actions\">\n        ${t === \"evenement\" ? `<button type=\"button\" class=\"etsi-btn\" id=\"etsi-adopter-apercu\" ${dis}>Aper\u00e7u de l'adoption</button>` : \"\"}\n        <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-adopter\" ${dis}>Adopter</button>\n        <span class=\"etsi-sep\"></span>\n        <label class=\"etsi-label\">Motif du rejet\n          <input type=\"text\" id=\"etsi-motif\" placeholder=\"facultatif\"></label>\n        <button type=\"button\" class=\"etsi-btn\" id=\"etsi-rejeter\" ${dis}>Rejeter</button>\n        ${attente}\n      </div></section>`;\n  }\n  if (k === 3) {\n    const cout = t === \"entite\" ? \"appels IA \u00b7 \u2248 6 \u00e0 8 min \u00b7 cr\u00e9e l'entit\u00e9 et ses instances\"\n      : (t === \"signal\" ? \"appels IA \u00b7 quelques minutes \u00b7 \u00e9crit le signal dans les fiches variables\"\n        : \"appels IA \u00b7 une \u00e0 plusieurs minutes \u00b7 \u00e9crit la fiche d'\u00e9v\u00e9nement\");\n    const liste = t === \"evenement\" ? `\n      <div class=\"etsi-label\">Ce qui sera impos\u00e9 au r\u00e9cit et appliqu\u00e9 \u00e0 l'\u00e9tape \u2463 \u2014 d\u00e9coche ce que tu ne veux pas</div>\n      <div id=\"etsi-plan\" class=\"etsi-plan\"><div class=\"etsi-muted\">Chargement de la liste\u2026</div></div>` : \"\";\n    return `<section class=\"etsi-carte etsi-carte-encours\">${tete(cout)}${liste}\n      <div class=\"etsi-actions\">\n        ${t === \"evenement\" ? `<button type=\"button\" class=\"etsi-btn\" id=\"etsi-verifier-liste\" ${dis}>V\u00e9rifier la liste (sans IA)</button>` : \"\"}\n        <button type=\"button\" class=\"etsi-btn\" id=\"etsi-essai\" ${dis}>Essai \u00e0 blanc (IA, rien n'est \u00e9crit)</button>\n        <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-injecter\" ${dis}>Injecter</button>\n        ${attente}\n      </div>\n      <p class=\"etsi-muted\">\u00ab Essai \u00e0 blanc \u00bb et \u00ab Injecter \u00bb sont payants et demandent un second clic.</p></section>`;\n  }\n  if (k === 4) {\n    return `<section class=\"etsi-carte etsi-carte-encours\">${tete(\"gratuit \u00b7 \u00e9crit dans le vault (trajectoires, relations, carte)\")}\n      <p class=\"etsi-muted\">Reprend les cases de l'\u00e9tape \u2462. Fais l'aper\u00e7u d'abord, et un commit git avant \u00ab Appliquer \u00bb.</p>\n      <div class=\"etsi-actions\">\n        <button type=\"button\" class=\"etsi-btn\" id=\"etsi-appliquer-apercu\" ${dis}>Aper\u00e7u de l'application</button>\n        <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-appliquer\" ${dis}>Appliquer</button>\n        ${attente}\n      </div></section>`;\n  }\n  return `<section class=\"etsi-carte etsi-carte-encours\">${tete(_etsiEsc(ETSI_A_VENIR[t][k - 1] || \"\"))}\n      <p class=\"etsi-muted\">Les rubriques de cette \u00e9tape arrivent avec le prochain patch (R4).\n        En attendant, l'ancien panneau garde toutes les actions.</p>\n      <div><button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-ancien\">Ouvrir dans l'ancien panneau</button></div>\n    </section>`;\n}\n\nfunction _etsiChoixPlan(hid) {   // R3 : num\u00e9ros \u00e0 sauter et \u00e0 inclure d'apr\u00e8s les cases\n  const plan = ETSI.plans[hid];\n  const choix = ETSI.choix[hid] || {};\n  const sauter = [], inclure = [];\n  (plan || []).forEach(o => {\n    if (o.deja || !(o.n in choix)) return;\n    if (o.alerte && choix[o.n]) inclure.push(o.n);\n    if (!o.alerte && !choix[o.n]) sauter.push(o.n);\n  });\n  return { sauter: sauter.join(\",\"), inclure: inclure.join(\",\") };\n}\n\nasync function _etsiChargerPlan(hid) {   // R3 : liste de l'\u00e9tape \u2463 en JSON (et_si_injecter.py --plan --json)\n  const z = document.getElementById(\"etsi-plan\");\n  if (!z) return;\n  if (!ETSI.plans[hid]) {\n    const d = await _etsiPost(\"/api/et_si/injecter/plan\", { id: hid });\n    let res = null;\n    try { res = JSON.parse(String(d.sortie || \"\").trim().split(\"\\n\").pop()); } catch (err) { res = null; }\n    if (!res || !res.ok) {\n      const zz = document.getElementById(\"etsi-plan\");\n      if (zz) zz.innerHTML = `<div class=\"etsi-erreur\">\u2717 ${_etsiEsc((res && res.error) || d.error || d.sortie || \"liste illisible\")}</div>`;\n      return;\n    }\n    ETSI.plans[hid] = res.ops || [];\n    if (!ETSI.choix[hid]) {\n      ETSI.choix[hid] = {};\n      ETSI.plans[hid].forEach(o => { if (!o.deja) ETSI.choix[hid][o.n] = !o.alerte; });\n    }\n  }\n  const zz = document.getElementById(\"etsi-plan\");\n  if (!zz || ETSI.choisi !== hid) return;\n  const ops = ETSI.plans[hid];\n  if (!ops.length) { zz.innerHTML = '<div class=\"etsi-muted\">Rien \u00e0 imposer ni \u00e0 appliquer : liste vide.</div>'; return; }\n  zz.innerHTML = ops.map(o => {\n    const al = o.alerte ? ` <span class=\"${o.deja ? \"etsi-muted\" : \"etsi-plan-alerte\"}\">${o.deja ? \"\u00b7\" : \"\u26a0\"} ${_etsiEsc(o.alerte)}</span>` : \"\";\n    if (o.deja) return `<div class=\"etsi-plan-ligne etsi-plan-deja\"><span>\u00b7</span><span>${o.n}. [${_etsiEsc(o.sc)}] ${_etsiEsc(o.texte)}${al}</span></div>`;\n    return `<label class=\"etsi-plan-ligne${o.alerte ? \" etsi-plan-l-alerte\" : \"\"}\"><input type=\"checkbox\" data-n=\"${o.n}\"\n        ${ETSI.choix[hid][o.n] ? \"checked\" : \"\"}><span>${o.n}. [${_etsiEsc(o.sc)}] ${_etsiEsc(o.texte)}${al}</span></label>`;\n  }).join(\"\");\n  zz.querySelectorAll(\"input[data-n]\").forEach(c => c.addEventListener(\"change\", () => {\n    ETSI.choix[hid][Number(c.dataset.n)] = c.checked;\n  }));\n}\n\nfunction _etsiCablerEtape(e, t, wc) {\n  const id = e.id;\n  const clic = (bid, fn) => { const b = document.getElementById(bid); if (b) b.addEventListener(\"click\", () => fn(b)); };\n  // \u2461 D\u00e9cider\n  const corpsAdopter = (apercu) => {\n    const p = document.getElementById(\"etsi-portee\");\n    const i = document.getElementById(\"etsi-intensite\");\n    return { id, portee: p ? p.value : \"\", intensite: i ? i.value : \"\", apercu };\n  };\n  const intensiteManque = () => {\n    const i = document.getElementById(\"etsi-intensite\");\n    if (i && !i.value) { i.focus(); _etsiMessage(\"Choisis d'abord l'intensit\u00e9.\"); return true; }\n    return false;\n  };\n  clic(\"etsi-adopter-apercu\", () => {\n    if (intensiteManque()) return;\n    _etsiAppel(id, \"\u2461 Aper\u00e7u de l'adoption\", \"/api/et_si/decider/adopter\", corpsAdopter(true), { lecture: true });\n  });\n  clic(\"etsi-adopter\", (b) => {\n    if (intensiteManque()) return;\n    if (!armer2(b, \"Confirmer l'adoption ?\")) return;\n    _etsiAppel(id, \"\u2461 Adopter\", \"/api/et_si/decider/adopter\", corpsAdopter(false));\n  });\n  clic(\"etsi-rejeter\", (b) => {\n    if (!armer2(b, \"Confirmer le rejet ?\")) return;\n    const m = document.getElementById(\"etsi-motif\");\n    _etsiAppel(id, \"\u2461 Rejeter\", \"/api/et_si/decider/rejeter\", { id, motif: m ? m.value : \"\" });\n  });\n  // \u2462 Injecter\n  if (document.getElementById(\"etsi-plan\")) _etsiChargerPlan(id);\n  clic(\"etsi-verifier-liste\", () => {\n    _etsiAppel(id, \"\u2462 V\u00e9rifier la liste\", \"/api/et_si/injecter/liste\", { id, ..._etsiChoixPlan(id) }, { lecture: true });\n  });\n  clic(\"etsi-essai\", (b) => {\n    if (!armer2(b, \"Confirmer (payant) ?\")) return;\n    _etsiAppel(id, \"\u2462 Essai \u00e0 blanc\", \"/api/et_si/injecter/apercu\", { id, ..._etsiChoixPlan(id) }, { lecture: true });\n  });\n  clic(\"etsi-injecter\", (b) => {\n    if (!armer2(b, \"Confirmer l'injection (payant) ?\")) return;\n    _etsiAppel(id, \"\u2462 Injecter\", \"/api/et_si/injecter/injecter\", { id, ..._etsiChoixPlan(id) });\n  });\n  // \u2463 Appliquer\n  clic(\"etsi-appliquer-apercu\", () => {\n    _etsiAppel(id, \"\u2463 Aper\u00e7u de l'application\", \"/api/et_si/appliquer/apercu\", { id }, { lecture: true });\n  });\n  clic(\"etsi-appliquer\", (b) => {\n    if (!armer2(b, \"Confirmer (\u00e9crit dans le vault) ?\")) return;\n    _etsiAppel(id, \"\u2463 Appliquer\", \"/api/et_si/appliquer/appliquer\", { id });\n  });\n}\n\nfunction _etsiMessage(texte) {   // R3 : message court dans \u00ab R\u00e9sultat \u00bb\n  const z = document.getElementById(\"etsi-resume\");\n  if (z) z.innerHTML = `<div class=\"etsi-res etsi-res-err\">${_etsiEsc(texte)}</div>`;\n  _etsiOnglet(\"resume\");\n}\n\nasync function _etsiAppel(hid, libelle, url, body, opts) {   // R3 : action courte ou longue, sans flux\n  if (ETSI.enCours) { _etsiOnglet(\"resume\"); return; }\n  const lecture = !!(opts && opts.lecture);\n  ETSI.enCours = { hid, libelle, t0: Date.now(), lignes: [], alertes: [], runId: null, lecture };\n  const journal = document.getElementById(\"etsi-journal\");\n  journal.textContent = `$ ${libelle}\\n`;\n  _etsiOnglet(\"resume\");\n  _etsiMajResume();\n  ETSI.minuteur = setInterval(_etsiMajResume, 1000);\n  if (ETSI.etatCourant && ETSI.etatCourant.id === hid) _etsiRendreCentre(ETSI.etatCourant);\n  const d = await _etsiPost(url, body);\n  const run = ETSI.enCours;\n  const sortie = String(d.sortie || d.error || \"\");\n  run.lignes = sortie.split(\"\\n\");\n  journal.textContent += sortie + \"\\n\";\n  run.alertes = run.lignes.filter(l => /^\\s*(\u26a0|\u2717)/.test(l)).map(l => l.trim());\n  const ok = !d.error && d.ok !== false;\n  await _etsiTerminer(ok, d.error && !d.sortie ? \"\" : \"\");\n  if (lecture) _etsiOnglet(\"journal\");\n}\n\n"
  ],
  [
   "remplacer",
   "  ETSI.refaire = null;\n  await _etsiRafraichir(run.hid);",
   "  ETSI.refaire = null;\n  if (!run.lecture) {   // R3 : une action qui \u00e9crit relit l'\u00e9tat ; un aper\u00e7u ne change rien\n    delete ETSI.plans[run.hid];\n    delete ETSI.choix[run.hid];\n    await _etsiRafraichir(run.hid);\n  } else if (ETSI.etatCourant && ETSI.etatCourant.id === run.hid) {\n    _etsiRendreCentre(ETSI.etatCourant);\n  }"
  ]
 ]
}''')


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
            if op[0] == "remplacer":
                c = texte.count(op[1])
                if c != 1:
                    sys.exit(f"✗ {rel}, modification {n} : texte d'origine trouvé {c} fois (attendu 1). "
                             "R1, R1b et R2 sont-ils appliqués ? Rien n'est écrit.")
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

    for rel in ("generator/et_si_injecter.py", "gui/app.py"):
        try:
            compile(nouveaux[rel], rel, "exec")
        except SyntaxError as e:
            sys.exit(f"✗ {rel} ne compile pas après modification ({e}). Rien n'est écrit.")
    print("✓ les deux fichiers Python compilent")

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
        shutil.copy2(p, p.with_name(p.name + ".bak_r3"))
        p.write_text(texte, encoding="utf-8")
    print("\n✓ écrit : " + ", ".join(nouveaux))
    print("  À faire : relancer Flask entièrement, puis Cmd-Maj-R.")


if __name__ == "__main__":
    main()
