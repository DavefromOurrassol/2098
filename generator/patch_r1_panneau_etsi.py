#!/usr/bin/env python3
"""
patch_r1_panneau_etsi.py — Ourrassol 2098 (20 décembre 2026)

Refonte du panneau « Et si ? », patch R1 : nouvel écran « 🔮 Et si ? » (menu « Ajouter au monde »),
en lecture seule :
  - liste des hypothèses à gauche (filtres Tous / Événements / Signaux / Entités, recherche,
    groupes À poursuivre / Étape ⑤ à la main / Terminées / Rejetées) ;
  - au centre, l'hypothèse choisie : en-tête, alertes, frise adaptée au type (événement 5 étapes,
    signal et entité 3), étapes faites repliées (rapport, check-list), étape en cours dépliée,
    étapes à venir en gris ; bouton « Ouvrir dans l'ancien panneau » (hypothèse présélectionnée) ;
  - l'ancienne entrée devient « Simulateur (ancien panneau) », inchangée.

Fichiers :
  generator/et_si_statut.py   option --tous (une ligne par hypothèse, un seul appel --dossiers)
  gui/app.py                  route POST /api/et_si/liste
  gui/templates/index.html    styles et bloc #tab-etsi
  gui/static/app.js           entrée de menu, showTab('etsi'), fonctions loadEtSi()…

Usage (depuis la racine du vault) :
    python3 generator/patch_r1_panneau_etsi.py            # aperçu, rien n'est écrit
    python3 generator/patch_r1_panneau_etsi.py --apply    # écrit (.bak_r1)
Après --apply : relancer Flask entièrement (app.py et index.html changent), puis Cmd-Maj-R.
"""
import json
import py_compile
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARQUEUR = "R1"
MARQUES = {"generator/et_si_statut.py": "def etat_tous():", "gui/app.py": "def et_si_liste():",
           "gui/templates/index.html": 'id="tab-etsi"', "gui/static/app.js": "async function loadEtSi("}
PATCHS = json.loads(r'''{
 "generator/et_si_statut.py": [
  [
   "              \"role\", \"etat\", \"description\"):\n        v = brut.get(k)",
   "              \"role\", \"etat\", \"description\", \"wild_card\"):   # R1 : wild_card\n        v = brut.get(k)"
  ],
  [
   "def etat(hid):",
   "def etat(hid, modifiees=None):   # R1 : modifiees précalculées pour la liste"
  ],
  [
   "    modifiee = hypothese_modifiee(hid) if sim else False",
   "    modifiee = (((hid in modifiees) if modifiees is not None else hypothese_modifiee(hid))\n                if sim else False)   # R1"
  ],
  [
   "\n\ndef main():",
   "\n\ndef modifiees_toutes():   # R1 : un seul appel à --dossiers pour toute la liste\n    try:\n        r = subprocess.run([sys.executable, str(GEN / \"simuler_et_si.py\"), \"--dossiers\"], cwd=GEN,\n                           capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)\n    except (OSError, subprocess.TimeoutExpired):\n        return set()\n    out, courant = set(), None\n    for ligne in r.stdout.splitlines():\n        if ligne.startswith(\"- \"):\n            courant = ligne[2:].split(\" :\", 1)[0].strip()\n        elif courant and \"hypothèse modifiée\" in ligne:\n            out.add(courant)\n    return out\n\n\ndef etat_tous():   # R1 : liste de l'écran « Et si ? » (lecture seule, aucun appel IA)\n    r = subprocess.run([sys.executable, str(GEN / \"simuler_et_si.py\"), \"--lister\", \"--json\"], cwd=GEN,\n                       capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)\n    try:\n        hyps = json.loads(r.stdout.strip().splitlines()[-1])\n    except (ValueError, IndexError):\n        return {\"ok\": False, \"error\": (r.stderr or r.stdout or \"liste illisible\").strip()[-500:]}\n    modifiees = modifiees_toutes()\n    out = []\n    for h in hyps:\n        hid = str(h.get(\"id\") or \"\").strip()\n        if not hid:\n            continue\n        try:\n            e = etat(hid, modifiees)\n        except Exception as ex:  # noqa: BLE001 -- une hypothèse illisible ne casse pas la liste\n            e = {\"type\": h.get(\"type\") or \"evenement\", \"statut\": \"?\", \"etape\": 0,\n                 \"alertes\": [f\"état illisible : {ex}\"], \"hypothese\": None}\n        fiche = e.get(\"hypothese\") or {}\n        out.append({\"id\": hid, \"nom\": h.get(\"nom\") or fiche.get(\"nom\") or hid, \"type\": e.get(\"type\"),\n                    \"date\": h.get(\"date\", fiche.get(\"date\")), \"wild_card\": bool(h.get(\"wild_card\")),\n                    \"scenarios\": fiche.get(\"scenarios\"), \"statut\": e.get(\"statut\"), \"etape\": e.get(\"etape\"),\n                    \"invalide\": bool(h.get(\"erreurs\")), \"alertes\": len(e.get(\"alertes\") or [])})\n    return {\"ok\": True, \"hypotheses\": out}\n\n\ndef main():"
  ],
  [
   "    ap.add_argument(\"--id\", required=True)\n    ap.add_argument(\"--json\", action=\"store_true\")\n    a = ap.parse_args()\n",
   "    ap.add_argument(\"--id\")\n    ap.add_argument(\"--tous\", action=\"store_true\", help=\"R1 : toutes les hypothèses (liste du GUI)\")\n    ap.add_argument(\"--json\", action=\"store_true\")\n    a = ap.parse_args()\n    if a.tous:   # R1\n        print(json.dumps(etat_tous(), ensure_ascii=False))\n        return\n    if not (a.id or \"\").strip():\n        ap.error(\"--id ou --tous requis\")\n"
  ]
 ],
 "gui/app.py": [
  [
   "@app.route(\"/api/et_si/injecter/<action>\", methods=[\"POST\"])",
   "@app.route(\"/api/et_si/liste\", methods=[\"POST\"])\ndef et_si_liste():   # R1 : écran « Et si ? », liste avec statut et étape (lecture seule)\n    pipeline_dir = Path(load_config().get(\"pipeline_dir\", \"\"))\n    try:\n        r = subprocess.run([sys.executable, \"et_si_statut.py\", \"--tous\", \"--json\"], cwd=pipeline_dir,\n                           capture_output=True, text=True, timeout=180, stdin=subprocess.DEVNULL)\n    except subprocess.TimeoutExpired:\n        return jsonify({\"error\": \"Délai dépassé (180 s)\"}), 504\n    except FileNotFoundError:\n        return jsonify({\"error\": f\"et_si_statut.py introuvable dans {pipeline_dir}\"}), 500\n    try:\n        payload = json.loads(r.stdout.strip().splitlines()[-1])\n    except (ValueError, IndexError):\n        return jsonify({\"error\": (r.stderr or r.stdout or \"réponse illisible\").strip()[-500:]}), 500\n    if not payload.get(\"ok\"):\n        return jsonify({\"error\": payload.get(\"error\", \"erreur inconnue\")}), 500\n    return jsonify(payload)\n\n\n@app.route(\"/api/et_si/injecter/<action>\", methods=[\"POST\"])"
  ]
 ],
 "gui/templates/index.html": [
  [
   "  </style>\n</head>",
   "\n    /* ── R1 (20 décembre 2026) : écran « Et si ? » ── */\n    #tab-etsi { display: none; flex-direction: column; height: 100%; box-sizing: border-box; min-height: 0; }\n    #tab-etsi.active { display: flex; }\n    .etsi-barre { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; padding: 14px 20px; border-bottom: 1px solid #e3e3e3; flex-shrink: 0; }\n    .etsi-layout { display: flex; flex: 1; min-height: 0; }\n    .etsi-liste { flex: 0 0 300px; overflow-y: auto; padding: 14px; border-right: 1px solid #e3e3e3; background: #fbfaf8; display: flex; flex-direction: column; gap: 8px; box-sizing: border-box; }\n    .etsi-centre { flex: 1; min-width: 0; overflow-y: auto; padding: 18px 24px; display: flex; flex-direction: column; gap: 12px; box-sizing: border-box; }\n    .etsi-sortie { flex: 0 0 320px; overflow-y: auto; padding: 14px; border-left: 1px solid #e3e3e3; box-sizing: border-box; }\n    .etsi-muted { font-size: 12px; color: #5f6873; }\n    .etsi-erreur { font-size: 12px; color: #b03a2e; }\n    .etsi-label { display: block; font-size: 11px; color: #5f6873; }\n    .etsi-label input { display: block; width: 100%; box-sizing: border-box; margin-top: 4px; padding: 6px 8px; border: 1px solid #c9ced6; border-radius: 5px; font: inherit; font-size: 12px; }\n    .etsi-btn { font: inherit; font-size: 12px; padding: 6px 12px; border-radius: 5px; border: 1px solid #c9ced6; background: #fff; color: #333; cursor: pointer; }\n    .etsi-btn:hover { border-color: #2a52a8; color: #2a52a8; }\n    .etsi-btn-p { background: #2a52a8; border-color: #2a52a8; color: #fff; font-weight: 600; }\n    .etsi-btn-p:hover { background: #1f4596; color: #fff; }\n    .etsi-filtres { display: flex; gap: 5px; flex-wrap: wrap; }\n    .etsi-filtres button { font: inherit; font-size: 11px; padding: 3px 9px; border-radius: 12px; border: 1px solid #c9ced6; background: #fff; cursor: pointer; }\n    .etsi-filtres button.actif { border-color: #2a52a8; background: #e8eefb; color: #2a52a8; font-weight: 600; }\n    .etsi-groupe { font: inherit; font-size: 11px; color: #5f6873; text-align: left; background: none; border: none; padding: 8px 0 2px; cursor: pointer; letter-spacing: .03em; text-transform: uppercase; }\n    .etsi-item { font: inherit; text-align: left; display: flex; flex-direction: column; gap: 4px; padding: 9px 11px; border: 1px solid #dde1e6; border-radius: 7px; background: #fff; cursor: pointer; }\n    .etsi-item:hover { border-color: #9fb3dc; }\n    .etsi-item.choisi { border-color: #2a52a8; background: #eef3fc; }\n    .etsi-item-nom { font-size: 13px; font-weight: 600; color: #1f2328; }\n    .etsi-item-meta { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; font-size: 11px; color: #5f6873; }\n    .etsi-item-etape { font-size: 11px; color: #1f4596; }\n    .etsi-pill { font-size: 10px; font-weight: 600; padding: 1px 7px; border-radius: 9px; white-space: nowrap; }\n    .etsi-pill-ev { background: #e3ecfa; color: #1f4596; }\n    .etsi-pill-sig { background: #f3e8fb; color: #6a3db5; }\n    .etsi-pill-ent { background: #e6f4ec; color: #21633d; }\n    .etsi-pill-wc { background: #fdf0e0; color: #8a4b0f; }\n    .etsi-pill-neutre { background: #eceff3; color: #374151; }\n    .etsi-pill-encours { background: #2a52a8; color: #fff; }\n    .etsi-tete-ligne { display: flex; gap: 7px; align-items: center; flex-wrap: wrap; }\n    .etsi-meta { font-size: 12px; color: #4b5563; }\n    .etsi-titre { margin: 8px 0 4px; font-size: 22px; }\n    .etsi-desc { margin: 4px 0 0; font-size: 13px; line-height: 1.5; color: #374151; max-width: 820px; }\n    .etsi-alertes { background: #fff8ec; border: 1px solid #f0d3a6; border-radius: 6px; padding: 8px 12px; font-size: 12px; color: #7a4a10; line-height: 1.5; }\n    .etsi-frise { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; font-size: 13px; }\n    .etsi-frise-fait { color: #21633d; font-weight: 600; }\n    .etsi-frise-encours { color: #fff; background: #2a52a8; padding: 3px 10px; border-radius: 13px; font-weight: 600; }\n    .etsi-frise-avenir { color: #6b7280; }\n    .etsi-frise-rejete { color: #b03a2e; font-weight: 600; }\n    .etsi-frise-sep { color: #9aa3ad; }\n    .etsi-carte { border: 1px solid #dde1e6; border-radius: 8px; padding: 10px 14px; background: #fff; display: flex; gap: 12px; align-items: center; flex-wrap: wrap; font-size: 13px; }\n    .etsi-carte-fait { border-left: 4px solid #2e7d4f; }\n    .etsi-carte-rejete { border-left: 4px solid #b03a2e; }\n    .etsi-carte-avenir { background: #f9fafb; color: #6b7280; font-size: 12px; }\n    .etsi-carte-avenir b { font-size: 13px; }\n    .etsi-carte-encours { border: 2px solid #2a52a8; flex-direction: column; align-items: stretch; gap: 10px; padding: 14px 18px; }\n    .etsi-carte-tete { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }\n    .etsi-carte-encours p { margin: 0; }\n    .etsi-fini { font-size: 13px; color: #21633d; font-weight: 600; }\n  </style>\n</head>"
  ],
  [
   "    <!-- ── Audit & édition de sujets (5 septembre 2026, chantier \"Suite",
   "    <!-- ── R1 (20 décembre 2026) : écran « Et si ? » (liste + parcours) ── -->\n    <div id=\"tab-etsi\" class=\"tab-content\">\n      <div class=\"etsi-barre\">\n        <span class=\"tab-page-title\" style=\"margin:0\">Et si ?</span>\n        <span class=\"etsi-muted\">Toute idée (événement, signal, entité) passe ici avant d'entrer dans le vault.</span>\n        <button type=\"button\" class=\"etsi-btn\" id=\"etsi-actualiser\" style=\"margin-left:auto\">↻ Actualiser</button>\n      </div>\n      <div class=\"etsi-layout\">\n        <aside class=\"etsi-liste\">\n          <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-nouvelle\" style=\"width:100%\">＋ Nouvelle hypothèse</button>\n          <label class=\"etsi-label\">Rechercher\n            <input type=\"text\" id=\"etsi-recherche\" placeholder=\"nom, scénario…\" autocomplete=\"off\"></label>\n          <div id=\"etsi-filtres\" class=\"etsi-filtres\">\n            <button type=\"button\" data-type=\"\" class=\"actif\">Tous</button>\n            <button type=\"button\" data-type=\"evenement\">Événements</button>\n            <button type=\"button\" data-type=\"signal\">Signaux</button>\n            <button type=\"button\" data-type=\"entite\">Entités</button>\n          </div>\n          <div id=\"etsi-liste-items\"></div>\n        </aside>\n        <main id=\"etsi-centre\" class=\"etsi-centre\">\n          <div class=\"etsi-muted\">Choisis une hypothèse dans la liste.</div>\n        </main>\n        <aside class=\"etsi-sortie\">\n          <div class=\"etsi-label\">Sortie</div>\n          <div class=\"etsi-muted\">Le résultat des actions s'affichera ici (prochains patchs).</div>\n        </aside>\n      </div>\n    </div>\n\n    <!-- ── Audit & édition de sujets (5 septembre 2026, chantier \"Suite"
  ]
 ],
 "gui/static/app.js": [
  [
   "    _navScriptsU3ap(['simuler_et_si']).forEach(e => nav.appendChild(e));",
   "    nav.appendChild(makeNavItem('etsi', '🔮', 'Et si ?', null, 'tab'));   // R1\n    _navScriptsU3ap(['simuler_et_si']).forEach(e => {   // R1 : l'ancien panneau reste accessible\n      const l = e.querySelector('.label');\n      if (l) l.textContent = 'Simulateur (ancien panneau)';\n      nav.appendChild(e);\n    });"
  ],
  [
   "    if (tab === 'config')    loadConfigForm();",
   "    if (tab === 'config')    loadConfigForm();\n    if (tab === 'etsi')      loadEtSi();   // R1"
  ],
  [
   null,
   "\n// ════════════════════════════════════════════════════════════════════════════\n// R1 (20 décembre 2026) : écran « Et si ? » — liste des hypothèses, en-tête,\n// frise et cartes d'étapes (lecture seule). Les actions arrivent avec R2-R5 ;\n// en attendant, « Ouvrir dans l'ancien panneau » mène au formulaire existant.\n// Routes : /api/et_si/liste (R1), /api/et_si/statut. Aucun appel IA.\n// ════════════════════════════════════════════════════════════════════════════\nconst ETSI = { liste: [], filtreType: \"\", recherche: \"\", choisi: null, cable: false,\n               ouverts: { poursuivre: true, main: true, terminees: false, rejetees: false } };\nconst ETSI_ETAPES = {\n  evenement: [\"Tester\", \"Décider\", \"Injecter\", \"Appliquer\", \"À la main\"],\n  signal: [\"Simuler\", \"Décider\", \"Injecter\"],\n  entite: [\"Vérifier\", \"Décider\", \"Injecter\"],\n};\nconst ETSI_NUM = [\"①\", \"②\", \"③\", \"④\", \"⑤\"];\nconst ETSI_TYPES = {\n  evenement: [\"événement\", \"etsi-pill-ev\"], signal: [\"signal\", \"etsi-pill-sig\"], entite: [\"entité\", \"etsi-pill-ent\"],\n};\nconst ETSI_GROUPES = [[\"poursuivre\", \"À poursuivre\"], [\"main\", \"Étape ⑤ à la main\"],\n                      [\"terminees\", \"Terminées\"], [\"rejetees\", \"Rejetées\"]];\nconst ETSI_A_VENIR = {\n  evenement: [\"simulation chiffrée, lecture IA, passe exhaustive\", \"adopter ou rejeter\",\n              \"écrit la fiche d'événement dans le vault\", \"trajectoires, relations, carte\",\n              \"fiches au passé, phrases, articles, règle de lore\"],\n  signal: [\"faits imposés au récit du signal\", \"adopter ou rejeter\", \"écrit le signal dans les fiches variables visées\"],\n  entite: [\"doublons et noms proches\", \"adopter ou rejeter\", \"crée l'entité et ses instances (≈ 6 à 8 min)\"],\n};\n\nfunction _etsiEsc(v) {\n  return String(v ?? \"\").replace(/&/g, \"&amp;\").replace(/</g, \"&lt;\").replace(/>/g, \"&gt;\").replace(/\"/g, \"&quot;\");\n}\n\nasync function _etsiPost(url, body) {\n  try {\n    const res = await fetch(url, { method: \"POST\", headers: { \"Content-Type\": \"application/json\" },\n                                   body: JSON.stringify(body || {}) });\n    return await res.json();\n  } catch (e) {\n    return { error: `Erreur réseau : ${e.message}` };\n  }\n}\n\nfunction _etsiType(t) { return ETSI_ETAPES[t] ? t : \"evenement\"; }\n\nfunction _etsiGroupe(h) {\n  if (h.statut === \"rejeté\") return \"rejetees\";\n  if (h.etape === 6) return \"terminees\";\n  if (h.etape === 5) return \"main\";\n  return \"poursuivre\";\n}\n\nfunction _etsiLibelleEtape(h) {\n  if (h.statut === \"rejeté\") return \"rejetée\";\n  if (h.etape === 6) return \"terminée\";\n  const noms = ETSI_ETAPES[_etsiType(h.type)];\n  const i = (h.etape || 1) - 1;\n  return noms[i] ? `${ETSI_NUM[i]} ${noms[i]} — à faire` : (h.statut || \"?\");\n}\n\nfunction _etsiCabler() {\n  if (ETSI.cable) return;\n  ETSI.cable = true;\n  document.querySelectorAll(\"#etsi-filtres button\").forEach(b => {\n    b.addEventListener(\"click\", () => {\n      ETSI.filtreType = b.dataset.type || \"\";\n      document.querySelectorAll(\"#etsi-filtres button\").forEach(x => x.classList.toggle(\"actif\", x === b));\n      _etsiRendreListe();\n    });\n  });\n  document.getElementById(\"etsi-recherche\").addEventListener(\"input\", (ev) => {\n    ETSI.recherche = ev.target.value.trim().toLowerCase();\n    _etsiRendreListe();\n  });\n  document.getElementById(\"etsi-actualiser\").addEventListener(\"click\", () => loadEtSi());\n  document.getElementById(\"etsi-nouvelle\").addEventListener(\"click\", () => _etsiAncienPanneau(null));\n}\n\nasync function loadEtSi() {\n  _etsiCabler();\n  const zl = document.getElementById(\"etsi-liste-items\");\n  zl.innerHTML = '<div class=\"etsi-muted\">Chargement de la liste…</div>';\n  const d = await _etsiPost(\"/api/et_si/liste\", {});\n  if (d.error || !d.ok) {\n    zl.innerHTML = `<div class=\"etsi-erreur\">✗ ${_etsiEsc(d.error || \"réponse illisible\")}</div>`;\n    return;\n  }\n  ETSI.liste = d.hypotheses || [];\n  _etsiRendreListe();\n  if (ETSI.choisi && ETSI.liste.some(h => h.id === ETSI.choisi)) _etsiChoisir(ETSI.choisi);\n}\n\nfunction _etsiRendreListe() {\n  const zl = document.getElementById(\"etsi-liste-items\");\n  zl.innerHTML = \"\";\n  const visibles = ETSI.liste.filter(h =>\n    (!ETSI.filtreType || _etsiType(h.type) === ETSI.filtreType) &&\n    (!ETSI.recherche || `${h.nom} ${h.id} ${(h.scenarios || []).join(\" \")}`.toLowerCase().includes(ETSI.recherche)));\n  if (!visibles.length) {\n    zl.innerHTML = '<div class=\"etsi-muted\">Aucune hypothèse ne correspond.</div>';\n    return;\n  }\n  ETSI_GROUPES.forEach(([cle, titre]) => {\n    const hs = visibles.filter(h => _etsiGroupe(h) === cle);\n    if (!hs.length) return;\n    const ent = document.createElement(\"button\");\n    ent.type = \"button\";\n    ent.className = \"etsi-groupe\";\n    ent.textContent = `${ETSI.ouverts[cle] ? \"▾\" : \"▸\"} ${titre} · ${hs.length}`;\n    ent.addEventListener(\"click\", () => { ETSI.ouverts[cle] = !ETSI.ouverts[cle]; _etsiRendreListe(); });\n    zl.appendChild(ent);\n    if (!ETSI.ouverts[cle]) return;\n    hs.forEach(h => {\n      const t = _etsiType(h.type);\n      const [libT, clsT] = h.wild_card ? [\"wild card\", \"etsi-pill-wc\"] : ETSI_TYPES[t];\n      const quand = t === \"entite\" ? (h.date ? `née en ${h.date}` : \"\") : (h.date ?? \"\");\n      const sc = Array.isArray(h.scenarios) ? (h.scenarios.length > 2 ? `${h.scenarios.length} scénarios` : h.scenarios.join(\", \"))\n        : (h.scenarios || \"\");\n      const b = document.createElement(\"button\");\n      b.type = \"button\";\n      b.className = \"etsi-item\" + (h.id === ETSI.choisi ? \" choisi\" : \"\");\n      b.innerHTML = `<span class=\"etsi-item-nom\">${h.wild_card ? \"⚡ \" : \"\"}${_etsiEsc(h.nom)}</span>\n        <span class=\"etsi-item-meta\"><span class=\"etsi-pill ${clsT}\">${libT}</span>${_etsiEsc([quand, sc].filter(Boolean).join(\" · \"))}</span>\n        <span class=\"etsi-item-etape\">${_etsiEsc(_etsiLibelleEtape(h))}${h.invalide ? \" · ⚠ invalide\" : (h.alertes ? ` · ⚠ ${h.alertes}` : \"\")}</span>`;\n      b.addEventListener(\"click\", () => _etsiChoisir(h.id));\n      zl.appendChild(b);\n    });\n  });\n}\n\nasync function _etsiChoisir(hid) {\n  ETSI.choisi = hid;\n  _etsiRendreListe();\n  const zc = document.getElementById(\"etsi-centre\");\n  zc.innerHTML = '<div class=\"etsi-muted\">Chargement du parcours…</div>';\n  const e = await _etsiPost(\"/api/et_si/statut\", { id: hid });\n  if (ETSI.choisi !== hid) return;   // un autre choix entre-temps\n  if (e.error) { zc.innerHTML = `<div class=\"etsi-erreur\">✗ ${_etsiEsc(e.error)}</div>`; return; }\n  _etsiRendreCentre(e);\n}\n\nfunction _etsiRendreCentre(e) {\n  const zc = document.getElementById(\"etsi-centre\");\n  const t = _etsiType(e.type);\n  const f = e.hypothese || {};\n  const h = ETSI.liste.find(x => x.id === e.id) || {};\n  const wc = f.wild_card === true || h.wild_card;\n  const noms = ETSI_ETAPES[t];\n  const rejete = e.statut === \"rejeté\";\n  const etape = e.etape === 6 ? noms.length + 1 : (e.etape || 1);\n  const pills = [`<span class=\"etsi-pill ${ETSI_TYPES[t][1]}\">${ETSI_TYPES[t][0]}</span>`];\n  if (f.mode) pills.push(`<span class=\"etsi-pill etsi-pill-neutre\">${_etsiEsc(f.mode)}</span>`);\n  if (wc) pills.push('<span class=\"etsi-pill etsi-pill-wc\">⚡ wild card</span>');\n  if (f.categorie) pills.push(`<span class=\"etsi-pill etsi-pill-neutre\">${_etsiEsc(f.categorie)}</span>`);\n  const sc = Array.isArray(f.scenarios) ? f.scenarios.join(\", \") : (f.scenarios || \"\");\n  const meta = [t === \"entite\" ? (f.date ? `née en ${f.date}` : \"\") : (f.date ?? \"\"),\n                f.scenario_ref ? `référence : ${f.scenario_ref}` : \"\", sc ? `scénarios : ${sc}` : \"\",\n                `statut : ${e.statut}`].filter(Boolean).join(\" · \");\n\n  let html = `<div class=\"etsi-tete\"><div class=\"etsi-tete-ligne\">${pills.join(\"\")}\n      <span class=\"etsi-meta\">${_etsiEsc(meta)}</span></div>\n    <h2 class=\"etsi-titre\">${_etsiEsc(f.nom || e.id)}</h2>\n    ${f.description ? `<p class=\"etsi-desc\">${_etsiEsc(f.description)}</p>` : \"\"}\n    ${f.role ? `<p class=\"etsi-desc\"><b>Rôle</b> : ${_etsiEsc(f.role)}${f.etat ? ` · <b>État</b> : ${_etsiEsc(f.etat)}` : \"\"}</p>` : \"\"}\n  </div>`;\n  if ((e.alertes || []).length) {\n    html += `<div class=\"etsi-alertes\">${e.alertes.map(a => `⚠ ${_etsiEsc(a)}`).join(\"<br>\")}</div>`;\n  }\n  html += '<nav class=\"etsi-frise\" aria-label=\"Étapes\">' + noms.map((n, i) => {\n    const k = i + 1;\n    const cls = rejete && k === 2 ? \"rejete\" : (k < etape ? \"fait\" : (k === etape ? \"encours\" : \"avenir\"));\n    const marque = cls === \"fait\" ? \"✓ \" : (cls === \"rejete\" ? \"✗ \" : \"\");\n    return `<span class=\"etsi-frise-${cls}\">${marque}${ETSI_NUM[i]} ${n}</span>`;\n  }).join('<span class=\"etsi-frise-sep\">—</span>') + \"</nav>\";\n\n  noms.forEach((n, i) => {\n    const k = i + 1;\n    if (rejete && k === 2) {\n      const d = e.decision || {};\n      html += `<div class=\"etsi-carte etsi-carte-rejete\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span class=\"etsi-muted\">Rejetée${d.date ? ` le ${_etsiEsc(d.date)}` : \"\"}${d.motif ? ` : ${_etsiEsc(d.motif)}` : \"\"}</span></div>`;\n      return;\n    }\n    if (k < etape) {\n      html += `<div class=\"etsi-carte etsi-carte-fait\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span class=\"etsi-muted\">${_etsiResumeFait(e, t, k)}</span></div>`;\n    } else if (k === etape && !rejete) {\n      html += `<section class=\"etsi-carte etsi-carte-encours\">\n        <div class=\"etsi-carte-tete\"><b>${ETSI_NUM[i]} ${n}</b><span class=\"etsi-pill etsi-pill-encours\">en cours</span>\n          <span class=\"etsi-muted\">${_etsiEsc(ETSI_A_VENIR[t][i] || \"\")}</span></div>\n        <p class=\"etsi-muted\">Les boutons de cette étape arrivent dans ce panneau avec les prochains patchs.\n          En attendant, l'ancien panneau garde toutes les actions.</p>\n        <div><button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-ancien\">Ouvrir dans l'ancien panneau</button></div>\n      </section>`;\n    } else {\n      html += `<div class=\"etsi-carte etsi-carte-avenir\"><b>${ETSI_NUM[i]} ${n}</b>\n        <span>${_etsiEsc(ETSI_A_VENIR[t][i] || \"\")}</span></div>`;\n    }\n  });\n  if (e.etape === 6) html += '<div class=\"etsi-fini\">✓ Parcours terminé.</div>';\n  zc.innerHTML = html;\n  zc.querySelectorAll(\"[data-obsidian]\").forEach(a => a.addEventListener(\"click\", (ev) => {\n    ev.preventDefault();\n    _panneauOuvrirDansObsidian(a.dataset.obsidian);\n  }));\n  const b = document.getElementById(\"etsi-ancien\");\n  if (b) b.addEventListener(\"click\", () => _etsiAncienPanneau(e.id));\n}\n\nfunction _etsiLien(chemin, texte) {\n  return chemin ? ` · <a href=\"#\" data-obsidian=\"${_etsiEsc(chemin)}\">${texte} ↗</a>` : \"\";\n}\n\nfunction _etsiResumeFait(e, t, k) {\n  const s = e.simulation || {};\n  const d = e.decision || {};\n  if (k === 1) {\n    if (t === \"entite\") return \"vérifiée (doublons et noms proches)\";\n    return `simulée${s.date ? ` le ${_etsiEsc(s.date)}` : \"\"}${t === \"signal\" ? \"\" : (s.passe ? \" · passe exhaustive\" : \" · sans passe exhaustive\")}`\n      + _etsiLien(s.rapport, \"Rapport\");\n  }\n  if (k === 2) {\n    return `adoptée${d.date ? ` le ${_etsiEsc(d.date)}` : \"\"}` + (d.portee ? ` · portée ${_etsiEsc(d.portee)}` : \"\")\n      + (d.intensite ? ` · intensité ${_etsiEsc(d.intensite)}` : \"\");\n  }\n  if (k === 3) return e.statut === \"injecté partiellement\" ? \"injectée partiellement\" : \"injectée dans le vault\";\n  if (k === 4) return `appliquée${e.applique ? ` le ${_etsiEsc(e.applique)}` : \"\"}` + _etsiLien(e.checklist, \"Check-list\");\n  return \"faite\";\n}\n\nasync function _etsiAncienPanneau(hid) {\n  await showScript(\"simuler_et_si\");\n  if (!hid) return;\n  // Présélectionne l'hypothèse dans la liste de l'ancien panneau (chargée en asynchrone).\n  for (let essai = 0; essai < 30; essai++) {\n    const sel = document.querySelector('#form-body [data-slug-type=\"hypotheses_et_si\"]');\n    if (sel && [...sel.options].some(o => o.value === hid)) {\n      sel.value = hid;\n      sel.dispatchEvent(new Event(\"change\", { bubbles: true }));\n      return;\n    }\n    await new Promise(r => setTimeout(r, 200));\n  }\n}\n"
  ]
 ]
}''')


def node_ok(chemin):
    """None si node absent ; sinon (ok, message)."""
    try:
        r = subprocess.run(["node", "--check", str(chemin)], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.returncode == 0, (r.stderr or "").strip()[-300:]


def main():
    apply = "--apply" in sys.argv
    nouveaux = {}
    for rel, reps in PATCHS.items():
        p = Path(rel)
        if not p.exists():
            sys.exit(f"✗ {rel} introuvable : lancer depuis la racine du vault. Rien n'est écrit.")
        texte = p.read_text(encoding="utf-8")
        if MARQUES[rel] in texte:
            sys.exit(f"✗ {rel} : patch déjà appliqué ({MARQUES[rel]}). Rien n'est écrit.")
        for n, (avant, apres) in enumerate(reps, 1):
            if avant is None:
                texte = texte.rstrip("\n") + "\n" + apres
                continue
            c = texte.count(avant)
            if c != 1:
                sys.exit(f"✗ {rel}, remplacement {n} : texte d'origine trouvé {c} fois (attendu 1). "
                         "Rien n'est écrit.")
            texte = texte.replace(avant, apres)
        nouveaux[rel] = texte
        print(f"✓ {rel} : {len(reps)} modification(s) prête(s)")

    for rel in ("generator/et_si_statut.py", "gui/app.py"):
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
    faits = []
    try:
        for rel, texte in nouveaux.items():
            p = Path(rel)
            shutil.copy2(p, p.with_name(p.name + ".bak_r1"))
            p.write_text(texte, encoding="utf-8")
            faits.append(p)
        py_compile.compile("generator/et_si_statut.py", doraise=True)
        py_compile.compile("gui/app.py", doraise=True)
    except Exception as e:  # noqa: BLE001 -- tout remettre en l'état
        for p in faits:
            shutil.copy2(p.with_name(p.name + ".bak_r1"), p)
        sys.exit(f"✗ échec ({e}) : fichiers restaurés depuis les .bak_r1.")
    print("\n✓ écrit : " + ", ".join(nouveaux))
    print("  À faire : relancer Flask entièrement, puis Cmd-Maj-R dans le navigateur.")


if __name__ == "__main__":
    main()
