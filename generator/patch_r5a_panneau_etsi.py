#!/usr/bin/env python3
"""
patch_r5a_panneau_etsi.py — Ourrassol 2098 (20 décembre 2026)

Refonte du panneau « Et si ? », patch R5a :
  - « ＋ Nouvelle hypothèse » ouvre l'assistant dans l'écran « Et si ? » (même assistant que
    l'ancien panneau : Proposer, suggestions à partir des lacunes, wild cards, lot, Vérifier,
    Ajouter) ; « ← Retour » garde le brouillon ; la liste se relit après un ajout ;
  - « ✏️ Modifier » dans l'en-tête d'une hypothèse : charge son bloc (Vérifier, puis Remplacer) ;
  - ④ sans fichier d'opérations : « Aperçu de l'application » et « Appliquer » masqués ;
  - ⑤ « Contrôle de la géographie » : second clic (appel IA).
Fichiers : gui/templates/index.html, gui/static/app.js (aucun fichier Python).

Usage (depuis la racine du vault) :
    python3 generator/patch_r5a_panneau_etsi.py            # aperçu
    python3 generator/patch_r5a_panneau_etsi.py --apply    # écrit (.bak_r5a)
Après --apply : relancer Flask entièrement (index.html change), puis Cmd-Maj-R.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARQUES = {"gui/templates/index.html": ".etsi-volet-barre", "gui/static/app.js": "function _etsiVolet("}
PATCHS = json.loads(r'''{"gui/static/app.js": [["remplacer", "    if (data.ok) {\n      afficherBlocEnregistre(statut, data);", "    if (data.ok) {\n      document.dispatchEvent(new CustomEvent('etsi:hypotheses'));   // R5a\n      afficherBlocEnregistre(statut, data);"], ["remplacer", "      if (ajoutes) {\n", "      if (ajoutes) {\n        document.dispatchEvent(new CustomEvent('etsi:hypotheses'));   // R5a\n"], ["remplacer", "      delete btnRemplacer.dataset.id;\n      await rafraichirListes();", "      delete btnRemplacer.dataset.id;\n      await rafraichirListes();\n      document.dispatchEvent(new CustomEvent('etsi:hypotheses'));   // R5a"], ["remplacer", "  return wrapper;\n}\n\n\n// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// PATCH_S27_GUI_PARCOURS", "  wrapper.chargerHypothese = async (id) => {   // R5a : \u00ab \u270f\ufe0f Modifier \u00bb de l'\u00e9cran \u00ab Et si ? \u00bb\n    await remplirModif();\n    selModif.value = id;\n    if (selModif.value !== id) { statut.style.color = '#b03a2e'; statut.textContent = `\u2717 ${id} introuvable dans hypotheses.yaml.`; return; }\n    btnCharger.click();\n    btnCharger.scrollIntoView({ behavior: 'smooth', block: 'center' });\n  };\n  return wrapper;\n}\n\n\n// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// PATCH_S27_GUI_PARCOURS"], ["remplacer", "  document.getElementById(\"etsi-nouvelle\").addEventListener(\"click\", () => _etsiAncienPanneau(null));", "  document.getElementById(\"etsi-nouvelle\").addEventListener(\"click\", () => _etsiVolet(null));   // R5a"], ["remplacer", "      <span class=\"etsi-meta\">${_etsiEsc(meta)}</span></div>", "      <span class=\"etsi-meta\">${_etsiEsc(meta)}</span>\n      <button type=\"button\" class=\"etsi-lien etsi-modifier\" id=\"etsi-modifier\" ${occupe ? \"disabled\" : \"\"}>\u270f\ufe0f Modifier</button></div>"], ["remplacer", "  if (b) b.addEventListener(\"click\", () => _etsiAncienPanneau(e.id));\n", "  if (b) b.addEventListener(\"click\", () => _etsiAncienPanneau(e.id));\n  const bm = document.getElementById(\"etsi-modifier\");   // R5a\n  if (bm) bm.addEventListener(\"click\", () => _etsiVolet(e.id));\n"], ["remplacer", "        <button type=\"button\" class=\"etsi-btn\" id=\"etsi-appliquer-apercu\" ${dis}>Aper\u00e7u de l'application</button>\n        <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-appliquer\" ${dis}>Appliquer</button>", "        ${e.operations ? `<button type=\"button\" class=\"etsi-btn\" id=\"etsi-appliquer-apercu\" ${dis}>Aper\u00e7u de l'application</button>\n        <button type=\"button\" class=\"etsi-btn etsi-btn-p\" id=\"etsi-appliquer\" ${dis}>Appliquer</button>` : \"\"}"], ["remplacer", "f.action === \"resume\" ? { confirmer: \"Confirmer (appel IA payant) ?\" } : {})", "f.action === \"audit\" ? {} : { confirmer: f.action === \"resume\" ? \"Confirmer (appel IA payant) ?\" : \"Confirmer (appel IA) ?\" })"], [null, "\n// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\n// R5a (20 d\u00e9cembre 2026) : volet \u00ab Nouvelle hypoth\u00e8se \u00bb dans l'\u00e9cran \u00ab Et si ? \u00bb\n// (m\u00eame assistant que l'ancien panneau : Proposer, suggestions, wild cards, lot, V\u00e9rifier,\n// Ajouter, Modifier/Remplacer) ; \u00ab \u270f\ufe0f Modifier \u00bb depuis l'en-t\u00eate d'une hypoth\u00e8se.\n// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\nfunction _etsiVolet(idModif) {\n  if (ETSI.choisi) ETSI.avantVolet = ETSI.choisi;\n  ETSI.choisi = null;\n  ETSI.etatCourant = null;\n  _etsiRendreListe();\n  if (!ETSI.volet) {\n    ETSI.volet = buildAssistantHypothese();\n    delete ETSI.volet.dataset.modeOnly;   // l'ancien panneau ne doit pas le masquer\n    ETSI.volet.style.display = \"\";\n    const aide = ETSI.volet.querySelector(\".yaml-form-zone > .option-desc\");\n    if (aide) aide.textContent = \"\u00c9cris l'id\u00e9e librement (date, chiffres, point d'arriv\u00e9e\u2026), puis \u00ab \u2728 Proposer \u00bb : \"\n      + \"l'IA remplit l'hypoth\u00e8se compl\u00e8te (un appel IA). Corrige le bloc si besoin, \u00ab V\u00e9rifier \u00bb, puis \u00ab Ajouter \u00bb. \"\n      + \"Rien n'est \u00e9crit avant \u00ab Ajouter \u00bb. La nouvelle hypoth\u00e8se appara\u00eet ensuite dans la liste, \u00e0 \u00ab \u2460 Tester \u00bb.\";\n  }\n  const zc = document.getElementById(\"etsi-centre\");\n  zc.innerHTML = \"\";\n  const retour = _el(\"button\", { type: \"button\", class: \"etsi-lien\", text: \"\u2190 Retour\" });\n  retour.addEventListener(\"click\", () => {\n    const hid = ETSI.avantVolet;\n    if (hid && ETSI.liste.some(h => h.id === hid)) { _etsiChoisir(hid); return; }\n    zc.innerHTML = '<div class=\"etsi-muted\">Choisis une hypoth\u00e8se dans la liste.</div>';\n  });\n  zc.append(_el(\"div\", { class: \"etsi-volet-barre\" }, retour,\n    _el(\"span\", { class: \"etsi-muted\", text: idModif ? \"Modifier l'hypoth\u00e8se, puis \u00ab V\u00e9rifier \u00bb et \u00ab Remplacer \u00bb.\"\n      : \"Le brouillon reste ici si tu reviens \u00e0 la liste.\" })), ETSI.volet);\n  if (idModif) ETSI.volet.chargerHypothese(idModif);\n}\n\n// La liste se relit quand l'assistant a \u00e9crit dans hypotheses.yaml (Ajouter, lot, Remplacer).\ndocument.addEventListener(\"etsi:hypotheses\", () => { if (ETSI.cable) loadEtSi(true); });\n"]], "gui/templates/index.html": [["remplacer", "    .etsi5-contenu select { font-size: 12px; margin-left: 6px; }\n", "    .etsi5-contenu select { font-size: 12px; margin-left: 6px; }\n    /* R5a : volet \u00ab Nouvelle hypoth\u00e8se \u00bb, bouton Modifier */\n    .etsi-volet-barre { display: flex; gap: 12px; align-items: center; margin: 0 0 10px; flex-wrap: wrap; }\n    .etsi-modifier { margin-left: auto; }\n    #etsi-centre .yaml-panel { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 10px 14px; }\n"]]}''')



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
                             "R1 à R4 sont-ils appliqués ? Rien n'est écrit.")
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
        shutil.copy2(p, p.with_name(p.name + ".bak_r5a"))
        p.write_text(texte, encoding="utf-8")
    print("\n✓ écrit : " + ", ".join(nouveaux))
    print("  À faire : relancer Flask entièrement, puis Cmd-Maj-R.")


if __name__ == "__main__":
    main()
