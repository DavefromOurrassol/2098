#!/usr/bin/env python3
"""
patch_r2_panneau_etsi.py — Ourrassol 2098 (20 décembre 2026)

Refonte du panneau « Et si ? », patch R2 : l'étape ① se fait dans sa carte.
  - carte ① (événement, signal) : bouton « Simuler » ; pour un événement, options payantes
    Lecture IA / Passe exhaustive (cocher la passe coche la lecture) / Nouveau tirage ; pour une
    wild card, note « lancées d'office » ; un lancement payant demande un second clic ;
  - « Refaire la simulation » sur la carte ① faite (tant que l'hypothèse n'est pas adoptée) ;
  - colonne « Sortie » : Résultat (⏳ minuteur, ✓ / ✗, durée, lignes ⚠ et ✗) et Journal complet
    (sortie en direct), bouton « ■ Arrêter » ; à la fin, l'état de l'hypothèse est relu ;
  - dates affichées en « 12/10/2026 20:51 ».
Même script qu'avant (simuler_et_si.py, lancé par /api/run comme l'ancien bouton « Lancer »).

Fichiers : gui/templates/index.html, gui/static/app.js (app.py inchangé).

Usage (depuis la racine du vault) :
    python3 generator/patch_r2_panneau_etsi.py            # aperçu
    python3 generator/patch_r2_panneau_etsi.py --apply    # écrit (.bak_r2)
Après --apply : relancer Flask (index.html change), puis Cmd-Maj-R.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARQUES = {"gui/templates/index.html": 'id="etsi-onglet-resume"',
           "gui/static/app.js": "function _etsiCarteSimuler("}
PATCHS = json.loads(r'''{
 "gui/templates/index.html": [
  [
   "remplacer",
   "    .etsi-fini { font-size: 13px; color: #21633d; font-weight: 600; }",
   "    .etsi-fini { font-size: 13px; color: #21633d; font-weight: 600; }\n    /* R2 : carte ① (Simuler) et colonne « Sortie » */\n    .etsi-options { border: 1px solid #e3e6ea; border-radius: 6px; padding: 8px 12px; display: flex; flex-direction: column; gap: 6px; font-size: 13px; }\n    .etsi-options legend { font-size: 11px; color: #5f6873; padding: 0 4px; }\n    .etsi-options label { display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; }\n    .etsi-note { margin: 0; font-size: 12px; color: #7a4a10; background: #fff8ec; border: 1px solid #f0d3a6; border-radius: 6px; padding: 8px 10px; }\n    .etsi-actions { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }\n    .etsi-btn:disabled { opacity: .5; cursor: not-allowed; }\n    .etsi-sortie { display: flex; flex-direction: column; gap: 10px; }\n    .etsi-sortie-tete { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; }\n    .etsi-onglet { font: inherit; font-size: 11px; padding: 3px 9px; border-radius: 12px; border: 1px solid #c9ced6; background: #fff; cursor: pointer; }\n    .etsi-onglet.actif { border-color: #2a52a8; background: #e8eefb; color: #2a52a8; font-weight: 600; }\n    #etsi-journal { margin: 0; flex: 1; min-height: 200px; overflow: auto; background: #f7f7f5; border: 1px solid #e3e3e3; border-radius: 6px; padding: 8px; font-size: 11px; white-space: pre-wrap; word-break: break-word; }\n    .etsi-res { border-radius: 6px; padding: 9px 11px; font-size: 13px; line-height: 1.5; }\n    .etsi-res-encours { background: #eef3fc; border: 1px solid #c9d6f0; color: #1f4596; }\n    .etsi-res-ok { background: #eaf7ef; border: 1px solid #b7e0c4; color: #21633d; }\n    .etsi-res-err { background: #fdeceb; border: 1px solid #f0b8b0; color: #b03a2e; }\n    .etsi-res-alertes { font-size: 12px; color: #7a4a10; background: #fff8ec; border: 1px solid #f0d3a6; border-radius: 6px; padding: 8px 10px; line-height: 1.5; word-break: break-word; }\n    .etsi-res-lignes { margin: 0; font-size: 11px; white-space: pre-wrap; word-break: break-word; color: #444; }"
  ],
  [
   "remplacer",
   "          <div class=\"etsi-label\">Sortie</div>\n          <div class=\"etsi-muted\">Le résultat des actions s'affichera ici (prochains patchs).</div>",
   "          <div class=\"etsi-sortie-tete\">\n            <button type=\"button\" class=\"etsi-onglet actif\" id=\"etsi-onglet-resume\">Résultat</button>\n            <button type=\"button\" class=\"etsi-onglet\" id=\"etsi-onglet-journal\">Journal complet</button>\n            <button type=\"button\" class=\"etsi-btn\" id=\"etsi-stop\" disabled style=\"margin-left:auto\">■ Arrêter</button>\n          </div>\n          <div id=\"etsi-resume\"><div class=\"etsi-muted\">Aucune action lancée depuis l'ouverture de la page.</div></div>\n          <pre id=\"etsi-journal\" hidden></pre>"
  ]
 ],
 "gui/static/app.js": [
  [
   "remplacer",
   "  document.getElementById(\"etsi-nouvelle\").addEventListener(\"click\", () => _etsiAncienPanneau(null));\n}",
   "  document.getElementById(\"etsi-nouvelle\").addEventListener(\"click\", () => _etsiAncienPanneau(null));\n  // R2 : colonne « Sortie »\n  document.getElementById(\"etsi-onglet-resume\").addEventListener(\"click\", () => _etsiOnglet(\"resume\"));\n  document.getElementById(\"etsi-onglet-journal\").addEventListener(\"click\", () => _etsiOnglet(\"journal\"));\n  document.getElementById(\"etsi-stop\").addEventListener(\"click\", async () => {\n    const run = ETSI.enCours;\n    if (!run || !run.runId) return;\n    try { await fetch(`/api/stop/${run.runId}`, { method: \"POST\" }); } catch (e) { /* le flux signalera la fin */ }\n  });\n}"
  ],
  [
   "entre",
   "function _etsiRendreCentre(e) {",
   "function _etsiLien(chemin, texte) {",
   "function _etsiRendreCentre(e) {   // R2 : étape ① dans sa carte (Simuler), « Refaire »\n  ETSI.etatCourant = e;\n  const zc = document.getElementById(\"etsi-centre\");\n  const t = _etsiType(e.type);\n  const f = e.hypothese || {};\n  const h = ETSI.liste.find(x => x.id === e.id) || {};\n  const wc = f.wild_card === true || h.wild_card;\n  const noms = ETSI_ETAPES[t];\n  const rejete = e.statut === \"rejeté\";\n  const etape = e.etape === 6 ? noms.length + 1 : (e.etape || 1);\n  const refaire = ETSI.refaire === e.id && t !== \"entite\" && etape <= 2;\n  const pills = [`<span class=\"etsi-pill ${ETSI_TYPES[t][1]}\">${ETSI_TYPES[t][0]}</span>`];\n  if (f.mode) pills.push(`<span class=\"etsi-pill etsi-pill-neutre\">${_etsiEsc(f.mode)}</span>`);\n  if (wc) pills.push('<span class=\"etsi-pill etsi-pill-wc\">⚡ wild card</span>');\n  if (f.categorie) pills.push(`<span class=\"etsi-pill etsi-pill-neutre\">${_etsiEsc(f.categorie)}</span>`);\n  const sc = Array.isArray(f.scenarios) ? f.scenarios.join(\", \") : (f.scenarios || \"\");\n  const meta = [t === \"entite\" ? (f.date ? `née en ${f.date}` : \"\") : (f.date ?? \"\"),\n                f.scenario_ref ? `référence : ${f.scenario_ref}` : \"\", sc ? `scénarios : ${sc}` : \"\",\n                `statut : ${e.statut}`].filter(Boolean).join(\" · \");\n\n  let html = `<div class=\"etsi-tete\"><div class=\"etsi-tete-ligne\">${pills.join(\"\")}\n      <span class=\"etsi-meta\">${_etsiEsc(meta)}</span></div>\n    <h2 class=\"etsi-titre\">${_etsiEsc(f.nom || e.id)}</h2>\n    ${f.description ? `<p class=\"etsi-desc\">${_etsiEsc(f.description)}</p>` : \"\"}\n    ${f.role ? `<p class=\"etsi-desc\"><b>Rôle</b> : ${_etsiEsc(f.role)}${f.etat ? ` · <b>État</b> : ${_etsiEsc(f.etat)}` : \"\"}</p>` : \"\"}\n  </div>`;\n  if ((e.alertes || []).length) {\n    html += `<div class=\"etsi-alertes\">${e.alertes.map(a => `⚠ ${_etsiEsc(a)}`).join(\"<br>\")}</div>`;\n  }\n  html += '<nav class=\"etsi-frise\" aria-label=\"Étapes\">' + noms.map((n, i) => {\n    const k = i + 1;\n    const cls = rejete && k === 2 ? \"rejete\" : (k < etape ? \"fait\" : (k === etape ? \"encours\" : \"avenir\"));\n    const marque = cls === \"fait\" ? \"✓ \" : (cls === \"rejete\" ? \"✗ \" : \"\");\n    return `<span class=\"etsi-frise-${cls}\">${marque}${ETSI_NUM[i]} ${n}</span>`;\n  }).join('<span class=\"etsi-frise-sep\">—</span>') + \"</nav>\";\n\n  noms.forEach((n, i) => {\n    const k = i + 1;\n    if (k === 1 && t !== \"entite\" && (refaire || (k === etape && !rejete))) {\n      html += _etsiCarteSimuler(e, t, n, wc, refaire);\n      return;\n    }\n    if (rejete && k === 2) {\n      const d = e.decision || {};\n      html += `<div class=\"etsi-carte etsi-carte-rejete\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span class=\"etsi-muted\">Rejetée${d.date ? ` le ${_etsiEsc(_etsiDate(d.date))}` : \"\"}${d.motif ? ` : ${_etsiEsc(d.motif)}` : \"\"}</span></div>`;\n      return;\n    }\n    if (k < etape) {\n      const refaireLien = (k === 1 && t !== \"entite\" && etape <= 2 && !ETSI.enCours)\n        ? ' · <a href=\"#\" data-refaire=\"1\">Refaire la simulation</a>' : \"\";\n      html += `<div class=\"etsi-carte etsi-carte-fait\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span class=\"etsi-muted\">${_etsiResumeFait(e, t, k)}${refaireLien}</span></div>`;\n    } else if (k === etape && !rejete) {\n      html += `<section class=\"etsi-carte etsi-carte-encours\">\n        <div class=\"etsi-carte-tete\"><b>${ETSI_NUM[i]} ${n}</b><span class=\"etsi-pill etsi-pill-encours\">en cours</span>\n          <span class=\"etsi-muted\">${_etsiEsc(ETSI_A_VENIR[t][i] || \"\")}</span></div>\n        <p class=\"etsi-muted\">Les boutons de cette étape arrivent dans ce panneau avec les prochains patchs.\n          En attendant, l'ancien panneau garde toutes les actions.</p>\n        <div><button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-ancien\">Ouvrir dans l'ancien panneau</button></div>\n      </section>`;\n    } else {\n      html += `<div class=\"etsi-carte etsi-carte-avenir\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span>${_etsiEsc(ETSI_A_VENIR[t][i] || \"\")}</span></div>`;\n    }\n  });\n  if (e.etape === 6) html += '<div class=\"etsi-fini\">✓ Parcours terminé.</div>';\n  zc.innerHTML = html;\n  zc.querySelectorAll(\"[data-obsidian]\").forEach(a => a.addEventListener(\"click\", (ev) => {\n    ev.preventDefault();\n    _panneauOuvrirDansObsidian(a.dataset.obsidian);\n  }));\n  const b = document.getElementById(\"etsi-ancien\");\n  if (b) b.addEventListener(\"click\", () => _etsiAncienPanneau(e.id));\n  const r = zc.querySelector(\"[data-refaire]\");\n  if (r) r.addEventListener(\"click\", (ev) => { ev.preventDefault(); ETSI.refaire = e.id; _etsiRendreCentre(e); });\n  _etsiCablerSimuler(e, t, wc);\n}\n\nfunction _etsiCarteSimuler(e, t, nom, wc, refaire) {   // R2\n  const occupe = !!ETSI.enCours;\n  const options = (t === \"evenement\" && !wc) ? `\n    <fieldset class=\"etsi-options\"><legend>Options payantes</legend>\n      <label><input type=\"checkbox\" id=\"etsi-opt-lecture\"> Lecture IA des conséquences\n        <span class=\"etsi-muted\">≈ 1 à 2 centimes par scénario</span></label>\n      <label><input type=\"checkbox\" id=\"etsi-opt-passe\"> Passe exhaustive : relire toutes les fiches\n        <span class=\"etsi-muted\">≈ 5 à 11 centimes par scénario, ≈ 30 s par lot de 15 fiches ; coche aussi la lecture IA</span></label>\n      ${e.simulation ? '<label><input type=\"checkbox\" id=\"etsi-opt-tirage\"> Nouveau tirage (ignorer le cache)</label>' : \"\"}\n    </fieldset>\n    <p class=\"etsi-muted\">Inutiles pour un simple événement tiré d'un article ; utiles si l'événement doit\n      changer des fiches existantes (étape ④).</p>` : \"\";\n  const note = wc ? `<p class=\"etsi-note\">⚡ Wild card : la lecture IA et la passe exhaustive sont lancées d'office\n      (payant ; ≈ 30 s par lot de 15 fiches, ≈ 15 min pour deux scénarios). Le contrôle des règles de lore passe avant.</p>`\n    : (t === \"signal\" ? '<p class=\"etsi-muted\">Un signal n\\'a ni lecture IA ni passe exhaustive : la simulation est gratuite.</p>' : \"\");\n  return `<section class=\"etsi-carte etsi-carte-encours\">\n    <div class=\"etsi-carte-tete\"><b>① ${_etsiEsc(nom)}</b>\n      <span class=\"etsi-pill etsi-pill-encours\">${refaire ? \"à refaire\" : \"en cours\"}</span>\n      <span class=\"etsi-muted\">sans option payante : gratuit, quelques secondes · rien n'est écrit dans le vault</span></div>\n    ${options}${note}\n    <div class=\"etsi-actions\">\n      <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-simuler\" ${occupe ? \"disabled\" : \"\"}>Simuler</button>\n      ${refaire ? '<button type=\"button\" class=\"etsi-btn\" id=\"etsi-refaire-annuler\">Annuler</button>' : \"\"}\n      ${occupe ? '<span class=\"etsi-muted\">Une action est en cours : attendre sa fin.</span>' : \"\"}\n    </div>\n  </section>`;\n}\n\nfunction _etsiCablerSimuler(e, t, wc) {   // R2\n  const lecture = document.getElementById(\"etsi-opt-lecture\");\n  const passe = document.getElementById(\"etsi-opt-passe\");\n  if (lecture && passe) {\n    passe.addEventListener(\"change\", () => { if (passe.checked) lecture.checked = true; });\n    lecture.addEventListener(\"change\", () => { if (!lecture.checked) passe.checked = false; });\n  }\n  const ann = document.getElementById(\"etsi-refaire-annuler\");\n  if (ann) ann.addEventListener(\"click\", () => { ETSI.refaire = null; _etsiRendreCentre(e); });\n  const btn = document.getElementById(\"etsi-simuler\");\n  if (!btn) return;\n  btn.addEventListener(\"click\", () => {\n    const args = [\"--id\", e.id];\n    const tirage = document.getElementById(\"etsi-opt-tirage\");\n    if (lecture && lecture.checked) args.push(\"--consequences-ia\");\n    if (passe && passe.checked) args.push(\"--passe-exhaustive\");\n    if (tirage && tirage.checked) args.push(\"--refaire\");\n    const payant = wc || args.includes(\"--consequences-ia\");\n    if (payant && !armer2(btn, \"Confirmer (payant) ?\")) return;\n    _etsiLancer(e.id, args, \"① Simuler\");\n  });\n}\n\n"
  ],
  [
   "entre",
   "function _etsiResumeFait(e, t, k) {",
   "async function _etsiAncienPanneau(hid) {",
   "function _etsiDate(v) {   // R2 : « 2026-10-12T20:51:03 » → « 12/10/2026 20:51 »\n  const m = /^(\\d{4})-(\\d{2})-(\\d{2})(?:[T ](\\d{2}):(\\d{2}))?/.exec(String(v || \"\"));\n  if (!m) return String(v ?? \"\");\n  return `${m[3]}/${m[2]}/${m[1]}` + (m[4] ? ` ${m[4]}:${m[5]}` : \"\");\n}\n\nfunction _etsiResumeFait(e, t, k) {\n  const s = e.simulation || {};\n  const d = e.decision || {};\n  if (k === 1) {\n    if (t === \"entite\") return \"vérifiée (doublons et noms proches)\";\n    return `simulée${s.date ? ` le ${_etsiEsc(_etsiDate(s.date))}` : \"\"}${t === \"signal\" ? \"\" : (s.passe ? \" · passe exhaustive\" : \" · sans passe exhaustive\")}`\n      + _etsiLien(s.rapport, \"Rapport\");\n  }\n  if (k === 2) {\n    return `adoptée${d.date ? ` le ${_etsiEsc(_etsiDate(d.date))}` : \"\"}` + (d.portee ? ` · portée ${_etsiEsc(d.portee)}` : \"\")\n      + (d.intensite ? ` · intensité ${_etsiEsc(d.intensite)}` : \"\");\n  }\n  if (k === 3) return e.statut === \"injecté partiellement\" ? \"injectée partiellement\" : \"injectée dans le vault\";\n  if (k === 4) return `appliquée${e.applique ? ` le ${_etsiEsc(_etsiDate(e.applique))}` : \"\"}` + _etsiLien(e.checklist, \"Check-list\");\n  return \"faite\";\n}\n\n// ── R2 : lancer une action longue (simuler_et_si.py via /api/run) et suivre sa sortie ──\nfunction _etsiOnglet(quoi) {\n  const resume = document.getElementById(\"etsi-resume\");\n  const journal = document.getElementById(\"etsi-journal\");\n  if (!resume || !journal) return;\n  resume.hidden = quoi !== \"resume\";\n  journal.hidden = quoi !== \"journal\";\n  document.getElementById(\"etsi-onglet-resume\").classList.toggle(\"actif\", quoi === \"resume\");\n  document.getElementById(\"etsi-onglet-journal\").classList.toggle(\"actif\", quoi === \"journal\");\n}\n\nfunction _etsiMajResume() {\n  const z = document.getElementById(\"etsi-resume\");\n  const run = ETSI.enCours;\n  if (!z || !run) return;\n  const s = Math.round((Date.now() - run.t0) / 1000);\n  const nom = (ETSI.liste.find(x => x.id === run.hid) || {}).nom || run.hid;\n  z.innerHTML = `<div class=\"etsi-res etsi-res-encours\">⏳ <b>${_etsiEsc(run.libelle)}</b> en cours, ${s} s<br>\n      <span class=\"etsi-muted\">${_etsiEsc(nom)} — ne pas recliquer ; le détail défile dans « Journal complet ».</span></div>`\n    + (run.alertes.length ? `<div class=\"etsi-res-alertes\">${run.alertes.slice(-6).map(_etsiEsc).join(\"<br>\")}</div>` : \"\");\n}\n\nasync function _etsiLancer(hid, args, libelle) {\n  if (ETSI.enCours) { _etsiOnglet(\"resume\"); return; }\n  ETSI.enCours = { hid, libelle, t0: Date.now(), lignes: [], alertes: [], runId: null };\n  const journal = document.getElementById(\"etsi-journal\");\n  journal.textContent = `$ simuler_et_si.py ${args.join(\" \")}\\n`;\n  _etsiOnglet(\"resume\");\n  _etsiMajResume();\n  if (ETSI.etatCourant && ETSI.etatCourant.id === hid) _etsiRendreCentre(ETSI.etatCourant);   // boutons grisés\n  let data = {};\n  try {\n    const res = await fetch(\"/api/run\", { method: \"POST\", headers: { \"Content-Type\": \"application/json\" },\n      body: JSON.stringify({ script_id: \"simuler_et_si\", args, force_llm_override: !!State.forceLlmOverride }) });\n    data = await res.json();\n  } catch (err) {\n    data = { error: `Erreur réseau : ${err.message}` };\n  }\n  if (!data.run_id) {\n    _etsiTerminer(false, data.error === \"Un script est déjà en cours\"\n      ? \"un autre script tourne déjà dans le GUI : attendre sa fin\" : (data.error || \"lancement refusé\"));\n    return;\n  }\n  ETSI.enCours.runId = data.run_id;\n  document.getElementById(\"etsi-stop\").disabled = false;\n  ETSI.minuteur = setInterval(_etsiMajResume, 1000);\n  const es = new EventSource(`/api/stream/${data.run_id}`);\n  es.onmessage = (ev) => {\n    const run = ETSI.enCours;\n    if (!run) { es.close(); return; }\n    const l = ev.data;\n    if (l.startsWith(\"[DONE]\")) {\n      es.close();\n      const m = l.match(/code=(-?\\d+)/);\n      _etsiTerminer(!!m && parseInt(m[1], 10) === 0, m && m[1] !== \"0\" ? `code de sortie ${m[1]}` : \"\");\n      return;\n    }\n    run.lignes.push(l);\n    journal.textContent += l + \"\\n\";\n    journal.scrollTop = journal.scrollHeight;\n    if (/^\\s*(⚠|✗|\\[ERROR\\]|\\[STOP\\])/.test(l)) run.alertes.push(l.trim());\n  };\n  es.onerror = () => { es.close(); if (ETSI.enCours) _etsiTerminer(false, \"connexion au serveur perdue\"); };\n}\n\nasync function _etsiTerminer(ok, raison) {\n  clearInterval(ETSI.minuteur);\n  const run = ETSI.enCours;\n  ETSI.enCours = null;\n  const stop = document.getElementById(\"etsi-stop\");\n  if (stop) stop.disabled = true;\n  if (!run) return;\n  const s = Math.round((Date.now() - run.t0) / 1000);\n  const duree = s >= 60 ? `${Math.floor(s / 60)} min ${s % 60} s` : `${s} s`;\n  const nom = (ETSI.liste.find(x => x.id === run.hid) || {}).nom || run.hid;\n  const derniere = run.lignes.filter(x => x.trim()).slice(-3);\n  const z = document.getElementById(\"etsi-resume\");\n  z.innerHTML = `<div class=\"etsi-res ${ok ? \"etsi-res-ok\" : \"etsi-res-err\"}\">${ok ? \"✓\" : \"✗\"} <b>${_etsiEsc(run.libelle)}</b>\n      — ${_etsiEsc(nom)} (${duree})${raison ? `<br>${_etsiEsc(raison)}` : \"\"}</div>`\n    + (run.alertes.length ? `<div class=\"etsi-label\">À voir</div><div class=\"etsi-res-alertes\">${run.alertes.slice(-8).map(_etsiEsc).join(\"<br>\")}</div>` : \"\")\n    + (!ok && derniere.length ? `<div class=\"etsi-label\">Dernières lignes</div><pre class=\"etsi-res-lignes\">${derniere.map(_etsiEsc).join(\"\\n\")}</pre>` : \"\")\n    + '<div class=\"etsi-muted\" id=\"etsi-maj\">Mise à jour du parcours…</div>';\n  ETSI.refaire = null;\n  await _etsiRafraichir(run.hid);\n  const maj = document.getElementById(\"etsi-maj\");\n  if (maj) maj.remove();\n}\n\nasync function _etsiRafraichir(hid) {   // R2 : relit l'état d'une hypothèse après une action\n  const e = await _etsiPost(\"/api/et_si/statut\", { id: hid });\n  if (e.error || !e.id) return;\n  const h = ETSI.liste.find(x => x.id === hid);\n  if (h) Object.assign(h, { etat: e, statut: e.statut, etape: e.etape, alertes: (e.alertes || []).length });\n  _etsiRendreListe();\n  if (ETSI.choisi === hid) _etsiRendreCentre(e);\n}\n\n"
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
                             "R1 et R1b sont-ils appliqués ? Rien n'est écrit.")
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
        shutil.copy2(p, p.with_name(p.name + ".bak_r2"))
        p.write_text(texte, encoding="utf-8")
    print("\n✓ écrit : " + ", ".join(nouveaux))
    print("  À faire : relancer Flask, puis Cmd-Maj-R.")


if __name__ == "__main__":
    main()
