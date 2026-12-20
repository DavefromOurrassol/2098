#!/usr/bin/env python3
"""
patch_b9_10_11_18.py — Ourrassol 2098 (20 décembre 2026)

Derniers défauts B9 des tests du 13 décembre, tous dans generator/inject_custom_events.py :

  10. Faux positif « nom propre absent » : « Genève-Bunker le Projet Mnémosyne ».
      _LIEN_U3AA reliait deux noms propres par « le, la, les, l', et » : les deux noms
      voisins étaient collés en un seul, introuvable. Ces mots ne relient plus.
      « de, du, des, d', pour, sur, au, aux, en » relient toujours (« Bureau des Territoires »).
  11. note_coherence « … Mnémosyne. ». » : plus de point après le guillemet fermant
      quand la citation finit déjà par . ! ? ou ….
  18. Titre de l'article dans [contexte article] : lu comme le site le lit
      (export_revues.nettoyer_corps), puis titre du corps (U4p), puis slug de l'article,
      puis nom de fichier. La ligne du terminal affiche le titre ET le nom de fichier.

Usage (depuis la racine du vault) :
    python3 generator/patch_b9_10_11_18.py            # aperçu + essais, rien n'est écrit
    python3 generator/patch_b9_10_11_18.py --apply    # écrit (.bak_b9_10_11_18)
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

CIBLE = Path("generator/inject_custom_events.py")
MARQUEUR = "B9-18"

REMPLACEMENTS = [
    # --- 10 ---
    (
        """_LIEN_U3AA = r"(?:\\s+(?:de|du|des|la|le|les|et|pour|sur|au|aux|en)\\s+|\\s+d['’]\\s*|\\s+l['’]\\s*|\\s+)\"""",
        """_LIEN_U3AA = r"(?:\\s+(?:de|du|des|pour|sur|au|aux|en)\\s+|\\s+d['’]\\s*|\\s+)"   # B9-10 : ni article ni « et »""",
    ),
    # --- 11 ---
    (
        """        + (f" : « {cit} »." if cit else ".") + " Textes repris de l'hypothèse, sans ajout.\"""",
        """        + ((f" : « {cit} »" + ("" if re.search(r"[.!?…]$", cit) else ".")) if cit else ".")   # B9-11
        + " Textes repris de l'hypothèse, sans ajout.\"""",
    ),
    # --- 18 : fonction ajoutée avant _texte_contexte_article ---
    (
        """def _texte_contexte_article(idea, scenario, max_chars=2800):""",
        '''def _titre_comme_le_site_b9_18(corps):
    """B9-18 : titre de l'article lu comme sur le site (export_revues.nettoyer_corps) ; "" sinon."""
    try:
        from export_revues import nettoyer_corps
        titre, _ = nettoyer_corps(corps, "")
        return " ".join(str(titre or "").replace("*", "").split())
    except (Exception, SystemExit):  # noqa: BLE001 -- le titre est un plus, jamais un blocage
        return ""


def _texte_contexte_article(idea, scenario, max_chars=2800):''',
    ),
    # --- 18 : ordre de lecture du titre ---
    (
        """            titre = str((fm.get("titre") or fm.get("title") if isinstance(fm, dict) else "")
                        or titre_corps or f.stem)""",
        """            titre = str((fm.get("titre") or fm.get("title") if isinstance(fm, dict) else "")
                        or _titre_comme_le_site_b9_18("\\n\\n".join(paras)) or titre_corps   # B9-18
                        or (str(fm.get("slug") or "").replace("_", " ") if isinstance(fm, dict) else "")
                        or f.stem)""",
    ),
    # --- 18 : ligne du terminal ---
    (
        """            print(f"  [contexte article] {f.name} (paragraphe {i + 1}/{len(paras)})")""",
        """            print(f"  [contexte article] « {titre} » — {f.name} (paragraphe {i + 1}/{len(paras)})")   # B9-18""",
    ),
]


def essais():
    """Contrôles sans IA ni écriture : regex du point 10, titres du point 18 sur 3 articles."""
    print("\n--- Essai point 10 (noms propres) ---")
    cap = r"[A-ZÀ-ÖØ-Þ][\w'’-]*"
    lien = r"(?:\s+(?:de|du|des|pour|sur|au|aux|en)\s+|\s+d['’]\s*|\s+)"
    seq = re.compile(cap + "(?:" + lien + cap + ")*")
    for ph in ("Les agents de Genève-Bunker le Projet Mnémosyne ont été arrêtés.",
               "Le Bureau des Territoires et Amazônia Viva signent un accord."):
        print(f"  {ph}\n    → {[m.group(0) for m in seq.finditer(ph)]}")

    print("\n--- Essai point 18 (titres, comme le site) ---")
    sys.path.insert(0, str(Path("generator").resolve()))
    try:
        from export_revues import nettoyer_corps
    except (Exception, SystemExit) as e:  # noqa: BLE001
        print(f"  ✗ import de export_revues impossible ({type(e).__name__}: {e}) : "
              "repli sur le titre du corps, le slug, puis le nom de fichier")
        return
    for sc in ("reference", "breakdown", "eco_communalism"):
        fichiers = sorted(Path("articles", sc).glob("*.md"))
        fichiers = [f for f in fichiers if not f.name.startswith("_")][:1]
        for f in fichiers:
            brut = f.read_text(encoding="utf-8", errors="ignore")
            m = re.match(r"^---\n(.*?)\n---\n?(.*)", brut, re.DOTALL)
            corps = m.group(2) if m else brut
            paras = [p.strip() for p in re.split(r"\n\s*\n", corps)
                     if p.strip() and not re.fullmatch(r"[-*_\s]{3,}", p.strip())]
            try:
                t, _ = nettoyer_corps("\n\n".join(paras), "")
            except Exception as e:  # noqa: BLE001
                t = f"(erreur {type(e).__name__})"
            print(f"  {f.name}\n    → « {' '.join(str(t or '').replace('*', '').split()) or '(vide)'} »")


def main():
    apply = "--apply" in sys.argv
    if not CIBLE.exists():
        sys.exit(f"✗ {CIBLE} introuvable : lancer depuis la racine du vault.")
    texte = CIBLE.read_text(encoding="utf-8")
    if MARQUEUR in texte:
        sys.exit(f"✗ patch déjà appliqué ({MARQUEUR} présent) : rien à faire.")

    nouveau = texte
    for n, (avant, apres) in enumerate(REMPLACEMENTS, 1):
        c = nouveau.count(avant)
        if c != 1:
            sys.exit(f"✗ remplacement {n} : texte d'origine trouvé {c} fois (attendu 1). Rien n'est écrit.")
        nouveau = nouveau.replace(avant, apres)
        print(f"✓ remplacement {n}/{len(REMPLACEMENTS)} prêt")

    try:
        compile(nouveau, str(CIBLE), "exec")
    except SyntaxError as e:
        sys.exit(f"✗ le fichier modifié ne compile pas ({e}). Rien n'est écrit.")
    print("✓ le fichier modifié compile")

    essais()

    if not apply:
        print("\nAperçu seulement. Relancer avec --apply pour écrire.")
        return
    bak = CIBLE.with_name(CIBLE.name + ".bak_b9_10_11_18")
    shutil.copy2(CIBLE, bak)
    CIBLE.write_text(nouveau, encoding="utf-8")
    r = subprocess.run([sys.executable, "-m", "py_compile", str(CIBLE)], capture_output=True, text=True)
    if r.returncode != 0:
        shutil.copy2(bak, CIBLE)
        sys.exit(f"✗ py_compile en échec, fichier restauré : {r.stderr.strip()}")
    print(f"\n✓ écrit : {CIBLE} (sauvegarde {bak.name})")
    print("  Rien à relancer : inject_custom_events.py est lancé en sous-processus.")


if __name__ == "__main__":
    main()
