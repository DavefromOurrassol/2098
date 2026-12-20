#!/usr/bin/env python3
"""
patch_r1b_panneau_etsi.py — Ourrassol 2098 (20 décembre 2026)

Retouches de l'écran « Et si ? » (R1) après le premier essai :
  - noms de la liste sans le statut collé (« … · simulé ») : nom lu dans la fiche de l'hypothèse ;
  - colonne centrale trop étroite : liste à 270 px, centre 320 px au moins, « Sortie » à 280 px ;
  - poignées pour redimensionner la liste et la colonne « Sortie » (largeur mémorisée,
    double-clic : largeur par défaut) ;
  - cartes de la liste toutes à pleine largeur ;
  - liste chargée une fois : revenir sur l'écran ne relit plus tout (« ↻ Actualiser » le fait) ;
  - chargement plus court : --lister et --dossiers lancés en parallèle (≈ 5 s au lieu de ≈ 10 s) ;
  - clic sur une hypothèse sans attente : l'état complet vient avec la liste.

Usage (depuis la racine du vault) :
    python3 generator/patch_r1b_panneau_etsi.py            # aperçu
    python3 generator/patch_r1b_panneau_etsi.py --apply    # écrit (.bak_r1b)
Après --apply : relancer Flask (index.html change), puis Cmd-Maj-R.
"""
import py_compile
import shutil
import sys
from pathlib import Path

MARQUEUR = "R1b"
LISTER_AVANT = """    r = subprocess.run([sys.executable, str(GEN / "simuler_et_si.py"), "--lister", "--json"], cwd=GEN,
                       capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    try:
        hyps"""
LISTER_APRES = """    from concurrent.futures import ThreadPoolExecutor   # R1b : --lister et --dossiers en parallèle
    with ThreadPoolExecutor(max_workers=1) as pool:
        f_modifiees = pool.submit(modifiees_toutes)
        r = subprocess.run([sys.executable, str(GEN / "simuler_et_si.py"), "--lister", "--json"], cwd=GEN,
                           capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    modifiees_pretes = f_modifiees.result()
    try:
        hyps"""
POIGNEES_JS = """
// R1b (20 décembre 2026) : poignées de l'écran « Et si ? ». La sortie est à DROITE de sa
// poignée (initPanelResizer) ; la liste est à GAUCHE de la sienne (largeur = souris − bord gauche).
initPanelResizer('#tab-etsi .etsi-sortie', 'etsi-resizer-sortie', 'ourrassol_etsi_sortie_largeur');
(function initEtsiListeResizer() {
  const panel = document.querySelector('#tab-etsi .etsi-liste');
  const resizer = document.getElementById('etsi-resizer-liste');
  if (!panel || !resizer) return;
  const CLE = 'ourrassol_etsi_liste_largeur', MIN = 200, MAX = 600;
  try {
    const l = parseInt(localStorage.getItem(CLE), 10);
    if (l >= MIN && l <= MAX) panel.style.width = `${l}px`;
  } catch (e) { /* stockage indisponible */ }
  let tire = false;
  resizer.addEventListener('mousedown', (e) => {
    tire = true;
    resizer.classList.add('dragging');
    document.body.classList.add('panel-resizing');
    e.preventDefault();
  });
  document.addEventListener('mousemove', (e) => {
    if (!tire) return;
    const l = Math.max(MIN, Math.min(MAX, e.clientX - panel.getBoundingClientRect().left));
    panel.style.width = `${l}px`;
  });
  document.addEventListener('mouseup', () => {
    if (!tire) return;
    tire = false;
    resizer.classList.remove('dragging');
    document.body.classList.remove('panel-resizing');
    try { localStorage.setItem(CLE, String(parseInt(panel.style.width, 10))); } catch (e) { /* rien */ }
  });
  resizer.addEventListener('dblclick', () => {
    panel.style.width = '';
    try { localStorage.removeItem(CLE); } catch (e) { /* rien */ }
  });
})();
"""
PATCHS = {
    "generator/et_si_statut.py": [
        ('"nom": h.get("nom") or fiche.get("nom") or hid,',
         '"nom": fiche.get("nom") or h.get("nom") or hid,'),
        ('"invalide": bool(h.get("erreurs")), "alertes": len(e.get("alertes") or [])})',
         '"invalide": bool(h.get("erreurs")), "alertes": len(e.get("alertes") or []),\n'
         '                    "etat": e})   # R1b : nom lu dans la fiche ; état complet (clic sans attente)'),
        (LISTER_AVANT, LISTER_APRES),
        ("    modifiees = modifiees_toutes()\n    out = []", "    modifiees = modifiees_pretes\n    out = []"),
    ],
    "gui/templates/index.html": [
        ("    .etsi-liste { flex: 0 0 300px;", "    .etsi-liste { flex: 0 0 auto; width: 270px;"),
        ("    .etsi-centre { flex: 1; min-width: 0;", "    .etsi-centre { flex: 1; min-width: 320px;"),
        ("    .etsi-sortie { flex: 0 0 320px; overflow-y: auto; padding: 14px; border-left: 1px solid #e3e3e3; box-sizing: border-box; }",
         "    .etsi-sortie { flex: 0 0 auto; width: 280px; overflow-y: auto; padding: 14px; border-left: 1px solid #e3e3e3; box-sizing: border-box; }   /* R1b */"),
        ("    .etsi-item { font: inherit; text-align: left;",
         "    .etsi-item { width: 100%; box-sizing: border-box; font: inherit; text-align: left;"),
        ("        </aside>\n        <main id=\"etsi-centre\"",
         "        </aside>\n        <div class=\"panel-resizer\" id=\"etsi-resizer-liste\" "
         "title=\"Glisser pour élargir/réduire la liste (double-clic : largeur par défaut)\"></div>\n"
         "        <main id=\"etsi-centre\""),
        ("        </main>\n        <aside class=\"etsi-sortie\">",
         "        </main>\n        <div class=\"panel-resizer\" id=\"etsi-resizer-sortie\" "
         "title=\"Glisser pour élargir/réduire la sortie (double-clic : largeur par défaut)\"></div>\n"
         "        <aside class=\"etsi-sortie\">"),
    ],
    "gui/static/app.js": [
        ("    if (tab === 'etsi')      loadEtSi();   // R1",
         "    if (tab === 'etsi')      loadEtSi(!ETSI.liste.length);   // R1 / R1b : liste gardée"),
        ("async function loadEtSi() {\n  _etsiCabler();\n",
         "async function loadEtSi(recharger = true) {\n  _etsiCabler();\n"
         "  if (!recharger) {   // R1b : retour sur l'écran, liste déjà chargée\n"
         "    _etsiRendreListe();\n"
         "    if (ETSI.choisi) _etsiChoisir(ETSI.choisi);\n"
         "    return;\n"
         "  }\n"),
        ("  zc.innerHTML = '<div class=\"etsi-muted\">Chargement du parcours…</div>';",
         "  const h0 = ETSI.liste.find(x => x.id === hid);   // R1b : état déjà lu avec la liste\n"
         "  if (h0 && h0.etat && h0.etat.id) { _etsiRendreCentre(h0.etat); return; }\n"
         "  zc.innerHTML = '<div class=\"etsi-muted\">Chargement du parcours…</div>';"),
        ("Chargement de la liste…</div>';",
         "Chargement de la liste… (relit toutes les hypothèses)</div>';"),
        (None, POIGNEES_JS),
    ],
}


def main():
    apply = "--apply" in sys.argv
    nouveaux = {}
    for rel, reps in PATCHS.items():
        p = Path(rel)
        if not p.exists():
            sys.exit(f"✗ {rel} introuvable : lancer depuis la racine du vault. Rien n'est écrit.")
        texte = p.read_text(encoding="utf-8")
        if MARQUEUR in texte:
            sys.exit(f"✗ {rel} : patch déjà appliqué ({MARQUEUR}). Rien n'est écrit.")
        for n, (avant, apres) in enumerate(reps, 1):
            if avant is None:   # ajout en fin de fichier
                texte = texte.rstrip("\n") + "\n" + apres
                continue
            c = texte.count(avant)
            if c != 1:
                sys.exit(f"✗ {rel}, remplacement {n} : texte d'origine trouvé {c} fois (attendu 1). "
                         "R1 est-il appliqué ? Rien n'est écrit.")
            texte = texte.replace(avant, apres)
        nouveaux[rel] = texte
        print(f"✓ {rel} : {len(reps)} modification(s) prête(s)")
    compile(nouveaux["generator/et_si_statut.py"], "et_si_statut.py", "exec")
    print("✓ et_si_statut.py compile")
    if not apply:
        print("\nAperçu seulement. Relancer avec --apply pour écrire.")
        return
    for rel, texte in nouveaux.items():
        p = Path(rel)
        shutil.copy2(p, p.with_name(p.name + ".bak_r1b"))
        p.write_text(texte, encoding="utf-8")
    py_compile.compile("generator/et_si_statut.py", doraise=True)
    print("\n✓ écrit : " + ", ".join(nouveaux))
    print("  À faire : relancer Flask, puis Cmd-Maj-R.")


if __name__ == "__main__":
    main()
