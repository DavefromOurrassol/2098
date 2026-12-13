# HANDOFF — 13 décembre 2026 (fin de séance)

Séance commencée le **2 décembre** (bloc 1 de A1) et reprise le **13 décembre** (fin du bloc 1,
bloc 2, petits contrôles). **A1 est clos** : la règle « pas d'enrichissement avant A1 » est levée.
Dépôt : documents du 2 déc commités (`6670de1`) ; deux commits de développement **poussés** :
`4124522` (U4u) et le commit U4v. `main` = `origin/main`, état du vault inchangé par les tests
(616 entités, 832 instances, 32 archétypes, 90 instances d'événements, 0 erreur). Branches
`test-a1b1` et `test-a1b2` supprimées. **Restent à commiter : ces 4 documents** (« Reste à faire » ①).

## Fait
- **A1, bloc 1 — Articles → « et si ? »** (article d'histoire fortress_world du 3 janvier 2098) :
  année seule, citations, incises, U4n (3 impacts ≤ 12), fiche U3aa fidèle, ④ en deux clics,
  entité depuis la Lecture IA, chemin signal (contrôles U4i vus), entité « comme entité ».
  Clé `titre` : aucun article n'en a (point sans objet).
- **A1, bloc 2 — carte S30** : rapport ① (sans objet ≠ mal formées), liste ④ dans le GUI
  (✓ / –, numéro absent, retraits de l'entrée), **relocalisation** de l'événement (Mali →
  `republique_federale_du_mande`, fiche placée à la main dans la zone quittée), **fiche au passé**
  (Front Souverainiste disparu), brouillon de règle de lore d'une entité disparue (B4).
- **Petits contrôles** : U4t, U4j, modifier puis resimuler (U4h), U4v — tous vus en réel.
- **U4u** (`instance_generation_common.py`) : instance imbriquée sous une clé récupérée ; sinon
  réponse sauvée dans `gui/logs/` (cause du 2 déc non confirmée, en A2).
- **U4v** (`et_si_dossiers.py`) : `scenarios` en chaîne lu comme une liste ; une entité limitée à
  un scénario n'a plus d'instances dans les 6.
- Outil `cherche_article_test.py` (lecture seule), commité avec U4u.
- **Décisions** : U4w (une nouvelle entité ne couvre par défaut que son scénario de référence ;
  « Scénarios : » de l'idée imposé) ; **refonte du panneau « Et si ? »** demandée (synthétique,
  un seul endroit où agir).

## Constats (détail en B9 du backlog, 18 points)
- **Avant l'enrichissement** : ✨ Proposer met `scenarios: tous` aux entités (U4w) ; le bloc
  enregistré par Ajouter peut différer du bloc relu (signal : nom, forces, polarité) ; acteurs
  propres à un monde et slugs recopiés dans un signal ; contrainte inventée sur un événement
  d'article ; description d'entité creuse.
- **Petits correctifs** : statut « injecté » pour une injection partielle ; id `n_ud` (œ) ;
  doublon d'entité refusé après l'appel IA ; faux positif « nom propre absent » ; « . ». » ;
  « Retiré … » coupé à 100 caractères ; portée globale par défaut ; options payantes non grisées
  pour un signal ; Sauter / Inclure non vidés ; partition à une partie ; relocalisation limitée à
  la zone quittée ; titre d'article.
- A2 : ⚠ anachronisme jamais vu ; citation « remplacée » restée obligatoire jamais vue à ⑤.

## Reste à faire (ordre conseillé)
1. **Commiter les 4 documents** (après `python3 generator/validate.py` et `git status`, fichiers
   nommés) : `documentation/BACKLOG_ACTIF.md`, `documentation/BACKLOG_ARCHIVE.md`,
   `documentation/USER_MANUAL_COMPLET.md`, `documentation/HANDOFF_13_DECEMBRE.md`, et la
   suppression de `documentation/HANDOFF_02_DECEMBRE.md` (rangé dans `documentation/Old/`).
2. **U4w + « enregistré ≠ relu »** (B9, points 1 et 2) : fournir d'emblée
   `generator/hypothese_depuis_texte.py`, `gui/static/app.js`, `gui/app.py` (routes ✨ Proposer,
   Vérifier, Ajouter, Articles → « comme entité »).
3. Points 3 à 6 de B9 (acteurs et slugs dans un signal, contrainte inventée, description
   d'entité), puis le patch groupé des petits correctifs (7 à 18).
4. Ensuite : partie C (C1 volume d'articles, conseil plancher 15), ou la **refonte du panneau**
   (maquette d'abord), un chantier lourd par séance.

## Rappels
- Relancer Flask entièrement après modif de `app.py` ; `app.js` seul : Cmd-Maj-R. Les scripts en
  sous-processus ne demandent pas de relance.
- Patchs : `.py` prêt dans `generator/` (vérifier le nom : pas de « (1) »), dry-run par défaut,
  `--apply`, sauvegardes `.bak_<tag>`, depuis la racine du vault.
- Une commande à la fois ; sorties dans `~/Documents/Ourrassol_sorties/<nom>.txt 2>&1`.
- Terminal sans clés d'API : `source ~/.zshrc`.
- Avant un commit : `validate.py`, `git status`, `git add` nommément (jamais `-A`). Hors commit :
  `documentation/need_action/localisation_review.md`, `generator/last_validated.json`,
  `documentation/Old/*`. git 2.17 : `git checkout -b`. Commandes de commit courtes, une par ligne.
- Branche jetable : `git add -u` + commit jetable, `git checkout main`, `rm` des fichiers non
  suivis du test, `git branch -D`. Relire un fichier d'une branche supprimée : `git log -g
  --oneline` puis `git show <commit>:<chemin>`.
- Simulateur : vider Sauter / Inclure entre deux hypothèses ; corriger `scenarios: tous` d'une
  entité avant Vérifier tant que U4w n'est pas fait.
