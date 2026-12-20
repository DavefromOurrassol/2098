# HANDOFF — 18 décembre 2026 (fin de séance ; documents rédigés le 20 déc)

Séance consacrée aux défauts B9 trouvés par les tests du 13 décembre. **Les correctifs « avant
l'enrichissement » sont faits** : la partie C peut commencer. Dépôt : documents du 13 déc commités
(`0dd5db0`), trois commits de développement **poussés** (vérifié le 20 déc : `git log
origin/main..main` vide). Vault inchangé (616 entités, 832 instances, 32 archétypes, 90 instances
d'événements, 0 erreur). Branche `test-u4w` supprimée. **Restent à commiter : ces documents**
(« Reste à faire » ①).

## Fait
- **U4w + U4x** (`patch_u4w_u4x.py`) : une nouvelle entité ne couvre que son scénario de référence
  (sauf scénarios imposés ou ligne « Scénarios : ») ; « Ajouter » relit l'hypothèse dans le
  fichier, la compare au bloc envoyé et l'affiche en cadre vert ; second clic sur ✨ Proposer à
  confirmer (Articles, Veille). Vus en réel.
- **U4y → U4ab** (`patch_b9_u4y_u4ab.py`) : acteur propre à un monde refusé dans un signal ; slug
  snake_case refusé dans les textes ; événement d'article : seule la citation en contrainte ;
  entité d'article : description = texte saisi. Vus en réel (✨ Proposer, sans Ajouter).
- **Petits correctifs** (`patch_b9_petits_1.py`, `patch_b9_petits_2.py`, U4ac → U4ak) : statut
  partiel d'entité, id par `slugs.slugify`, doublon d'entité refusé avant l'appel IA, « … » des
  faits retirés, Sauter / Inclure vidés (vu en réel), portée à choisir pour un événement d'un
  scénario, signal grisé avant simulation, partition à une partie convertie, événement non
  relocalisé signalé.

## Constats
- Écart « enregistré ≠ relu » du 13 déc : « Ajouter » écrit la zone de texte telle quelle ; cause
  probable, un second clic sur ✨ Proposer (non prouvé). Détail en A2.
- Options payantes d'un signal : la cause était le type inconnu avant simulation, pas un nom de case.
- Non vus en réel : U4ai, U4ac, U4ah, U4aj, U4ak (en A2).

## Reste à faire (ordre conseillé)
1. **Commiter les documents** (après `validate.py` et `git status`, fichiers nommés) :
   `documentation/BACKLOG_ACTIF.md`, `documentation/BACKLOG_ARCHIVE.md`,
   `documentation/HANDOFF_18_DECEMBRE.md` (+ `USER_MANUAL_COMPLET.md` s'il est mis à jour), et la
   suppression de `documentation/HANDOFF_13_DECEMBRE.md` (rangé dans `documentation/Old/`).
2. **B9, points 10, 11, 18** : trouver d'abord les scripts (`grep -rln "nom propre absent"`,
   `"note_coherence"`, `"contexte article"` dans `generator/` et `gui/`), puis un patch groupé.
3. **Partie C** : C1 (volume d'articles, plancher conseillé 15 par revue), ou la **refonte du
   panneau « Et si ? »** (maquette d'abord), un chantier lourd par séance.

## Rappels
- Relancer Flask entièrement après modif de `app.py` ; `app.js` seul : Cmd-Maj-R. Les scripts en
  sous-processus ne demandent pas de relance.
- Patchs : `.py` prêt dans `generator/` (vérifier le nom : pas de « (1) »), dry-run par défaut,
  `--apply`, sauvegardes `.bak_<tag>`, depuis la racine du vault.
- Une commande à la fois ; sorties dans `~/Documents/Ourrassol_sorties/<nom>.txt 2>&1`.
- Avant un commit : `validate.py`, `git status`, `git add` nommément (jamais `-A`). Hors commit :
  `documentation/need_action/localisation_review.md`, `generator/last_validated.json`,
  `documentation/Old/*`. git 2.17 : `git checkout -b`. Commandes de commit courtes, une par ligne.
- Branche jetable avec un patch non commité : le patch suit la branche ; ne pas faire le commit
  jetable (`git add -u`), restaurer seulement les fichiers écrits par le test
  (`git checkout -- <fichier>`), puis `git checkout main`, `git branch -D`.
- Tester ✨ Proposer sans « Ajouter » : rien n'est écrit, pas besoin de branche.
