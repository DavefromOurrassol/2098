# HANDOFF — 20 décembre 2026 (fin de séance)

Séance consacrée aux trois derniers défauts B9 du 13 décembre et à la **refonte du panneau
« Et si ? »**, terminée (R1 → R5b). Dépôt : documents du 18 déc commités (`96305de`) ; commits de
développement **tous poussés** : `65e8b80` (B9 10/11/18), `b05ebf0` (R1 + R1b), R2, `cddad61`
(R3), `d7d6d3d` (R4), `4ea6b86` (R5a), `9ac4c00` (R5b). Vault : 616 entités, 832 instances,
32 archétypes, 90 instances d'événements, 0 erreur. **Restent à commiter : ces documents**
(« Reste à faire » ①).

## Fait
- **B9 10, 11, 18** (`patch_b9_10_11_18.py`, `inject_custom_events.py`) : plus de faux « nom
  propre absent » sur deux noms reliés par « le » ; plus de « . ». » dans `note_coherence` ; titre
  de l'article dans `[contexte article]` lu comme sur le site.
- **Refonte du panneau** (maquette validée d'abord : artefact « Maquette panneau Et si ») :
  - **R1 / R1b** : écran « 🔮 Et si ? » (menu Ajouter au monde), liste groupée avec recherche et
    filtres, chargement en parallèle, clic immédiat, poignées de largeur ;
  - **R2** : ① Simuler dans sa carte, colonne Sortie (Résultat, Journal complet, Arrêter) ;
  - **R3** : ② ③ ④ dans leurs cartes, ③ en **cases à cocher** (plus de numéros Sauter / Inclure) ;
  - **R4** : ⑤ en **liste de contrôle** (fait / à faire, case « rubrique faite »), **« Clore
    l'hypothèse »** / « Rouvrir » (`<id>.clos.json`), ④ sans fichier d'opérations : **« Marquer
    comme appliquée à la main »** ;
  - **R5a** : volet « Nouvelle hypothèse » au centre, « ✏️ Modifier » dans l'en-tête ;
  - **R5b** : **lot d'entités par cases** dans la liste, ancien panneau retiré du menu.
- Vus en réel : liste, simulation (Invasion du Brésil), aperçu d'adoption, Genève **appliquée à la
  main et close**, Piratage appliqué (0 opération), ⑤ (3 rubriques), relecture du lore, **close** ;
  volet, Modifier, bandeau du lot.

## Constats
- Le Python de l'iMac refuse un patch dont une ligne très longue contient des accents
  (« Non-UTF-8 code starting with '\xc3' ») : données embarquées avec `ensure_ascii=True`.
- new_sustainability : 22 relations à sens unique (relecture du lore), sans lien avec ce chantier.
- Non vus en réel : ③ cases et injection réelle d'un événement, lot d'entités lancé, « Rouvrir »,
  B9 10/11/18 (en A2).

## Reste à faire (ordre conseillé)
1. **Commiter les documents** (après `validate.py` et `git status`, fichiers nommés) :
   `documentation/BACKLOG_ACTIF.md`, `documentation/BACKLOG_ARCHIVE.md`,
   `documentation/USER_MANUAL_COMPLET.md`, `documentation/HANDOFF_20_DECEMBRE.md`, et la
   suppression de `documentation/HANDOFF_18_DECEMBRE.md` (rangé dans `documentation/Old/`).
2. **Partie C** : C1 (volume d'articles, plancher conseillé 15 par revue) ; l'écran « Et si ? »
   sert au fil de l'eau (cocher en A2 ce qui se présente).
3. Après quelques jours d'usage : **retirer le code mort de l'ancien panneau** (B9).

## Rappels
- Relancer Flask entièrement après modif de `app.py` ou `index.html` ; `app.js` seul : Cmd-Maj-R.
- Patchs : `.py` prêt dans `generator/`, aperçu par défaut, `--apply`, `.bak_<tag>`, depuis la
  racine du vault ; sorties dans `~/Documents/Ourrassol_sorties/<nom>.txt 2>&1` ; une commande à
  la fois.
- Avant un commit : `validate.py`, `git status`, `git add` nommément (jamais `-A`). Hors commit :
  `documentation/need_action/localisation_review.md`, `generator/last_validated.json`,
  `documentation/Old/*`, `generator/state/dernier_et_si.json`, rapports de `need_action/` et
  fichiers des hypothèses d'exemple (Brésil). **À commiter** : `generator/state/et_si_dossiers.json`
  (suivi par git), clôtures `.clos.json`, journaux `.applique.json` et check-lists
  `et_si_<id>_reste_a_faire.md` d'une hypothèse réelle (état du monde ; fait le 20 déc pour
  Genève et Piratage).
- Les marques « rubrique faite » de l'étape ⑤ ne valent que dans ce navigateur.
