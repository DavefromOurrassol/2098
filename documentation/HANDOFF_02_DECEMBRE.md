# HANDOFF — 2 décembre 2026 (fin de séance)

Deux séances depuis le dernier handoff : **22 novembre** (U4i → U4r) et **2 décembre** (test de
la wild card de bout en bout, U4s, U4t). Chantier **unification** : contrôles de ✨ Proposer,
Outils directs retirés, petits points du groupe 2. Aucun enrichissement du vault (règle A / C
respectée). Dépôt : documents du 21 nov commités en début de séance ; **huit commits** de
développement, **tous poussés** (`main` = `origin/main`) : `7e4013f` (U4i, U4i2, U4j, U4k),
`55943b5` (U4l, U4m, U4n), `c6a581f` (U4o), `a0812bf` (U4p + suppression d'une hypothèse
d'essai), `11ec444` (U4q), `8174730` (U4r), `f34ab7c` (U4s), `23991ef` (U4t). **Restent à
commiter : ces 4 documents** (voir « Reste à faire » ①).

## Fait
- **U4i / U4i2** (`inject_custom_signals.py`) : chiffres des contraintes repris tels quels dans
  les signaux (consigne + contrôle, relance) ; aucun nombre hors années dans la trajectoire.
- **U4j** (`hypothese_depuis_texte.py`) : polarités par scénario limitées aux scénarios couverts.
- **U4k** (`scripts_config.json`, `app.js`, `simuler_et_si.py`, `appliquer_et_si.py`) : « Outils
  directs » retirés ; « Traiter la file des entités (fantômes) » dans Entretien.
- **U4l** : acteur propre à un monde refusé dans une wild card ; **U4m** : l'extracteur d'articles
  écarte les incises et signale les anachronismes ; **U4n** : événement d'article plafonné à 3
  impacts de force 12.
- **U4o** : forces par scénario expliquées à l'IA ; **U4t** (2 déc) : écart de 3 points au plus
  ramené à une seule force.
- **U4p** : cosmétiques (« (mois inconnu) », double guillemet, suffixe d'id réaligné, libellé
  « écarté (pas un événement) », contexte U3s).
- **U4q** (`app.js`) : date d'observation de la veille imposée. Vu en réel sans erreur.
- **U4r** (`app.py`, `app.js`, `et_si_main.py`) : routes `/api/yaml/append`,
  `/api/idees/proposer` et assistant texte libre supprimés (≈ 400 lignes) ; GUI vu sans régression.
- **Wild card de bout en bout** (2 déc, branche `test-u4`, Zéro-R) : proposer → simuler (Passe
  sur 6 scénarios, ≈ 40 min) → adopter → injecter → ④ → ⑤. Forces 25-35 conservées dans les 6
  fiches, `wild_card: true`, règle « fait établi » et badge ⚡, refus de modifier une hypothèse
  injectée, liste ④ et réciprocité vues. Branche supprimée, main propre (32 archétypes, 90
  instances, 0 erreur).
- **U4s** (2 déc, défaut trouvé par ce test) : un scénario nommé dans le nom, la description ou
  une contrainte est refusé (ces textes sont imposés dans les six mondes) ; nom entre guillemets
  dans la règle « fait établi ». Vu en réel.
- Décisions : hypothèse `alliance_des_territoires_froids_europeens` supprimée ; colonnes
  « Réalisation » / « Impact » vides = normal ; U3bd sans objet ; Passe en parallèle laissée ⚪ ;
  branches `test-s30`, `test-s30b` supprimées ; signal `remboursement_chatbots_therapeutes_2040`
  classé en C (à injecter plus tard) ; **règle précisée** : pas d'enrichissement tant que A1 n'est
  pas fait, A2 reste ouvert en surveillance.

## Constats
- La contre-lecture de la Passe a confirmé 18 obligatoires sur 127 (Zéro-R), dont certains
  discutables : à relire à l'étape ⑤.
- Relations à sens unique « HORS hypothèse » nombreuses (17 à 28 par scénario), surtout vers
  `dr_ananya_rao`, `territoire_autonome_de_karachi_biosyn`, `gouvernance_ia_de_l_archipel_petrolier`
  (C4).
- Un « 30 % » inventé dans `registre_evenements.md` (C4) ; Kharg-9 encore sujet d'un article (A2).
- La règle « fait établi » apparaît 6 fois pour une wild card « tous » : à vérifier qu'elle est
  bien rangée par scénario avant de l'ajouter (A2).

## Reste à faire (ordre conseillé)
1. **Commiter les 4 documents** (après `python3 generator/validate.py` et `git status`, fichiers
   nommés) : `documentation/BACKLOG_ACTIF.md`, `documentation/BACKLOG_ARCHIVE.md`,
   `documentation/USER_MANUAL_COMPLET.md`, `documentation/HANDOFF_02_DECEMBRE.md`, et la
   suppression de `documentation/HANDOFF_21_NOVEMBRE.md` (rangé dans `documentation/Old/`).
2. **A1, bloc 1 — Articles → « et si ? »** (≈ 1 h) : article d'un autre scénario avec clé `titre`,
   chemin signal, entité de bout en bout, U4m, U4p, U4n, boutons de l'étape ⑤.
3. **A1, bloc 2 — S30 carte** (≈ 45 min, branche jetable) : `nouvelle_zone` ou zone vidée.
4. Petits contrôles A1 (un appel chacun) : U4t (rouille du blé), U4j, modifier puis resimuler.
5. Ensuite seulement : partie C (enrichissement), ou un chantier lourd de B9 par séance.

## Rappels
- Relancer Flask entièrement après modif de `app.py` ; `app.js` seul : Cmd-Maj-R. Les scripts en
  sous-processus ne demandent pas de relance.
- Patchs : `.py` prêt dans `generator/` (vérifier le nom : pas de « (1) »), dry-run par défaut,
  `--apply`, sauvegardes `.bak_<tag>`, depuis la racine du vault.
- Une commande à la fois ; sorties dans `~/Documents/Ourrassol_sorties/<nom>.txt 2>&1`.
- Avant un commit : `validate.py`, `git status`, `git add` nommément (jamais `-A`). Hors commit :
  `documentation/need_action/localisation_review.md`, `generator/last_validated.json`,
  `documentation/Old/*`. git 2.17 : `git checkout -b`. **Commandes de commit courtes**, une par
  ligne (une longue commande enchaînée est restée bloquée le 22 nov).
- Branche jetable : sortir avec `git add -u` + commit jetable, `git checkout main`, `rm` des
  fichiers non suivis du test, `git branch -D` (manuel, « Essayer une écriture sans la garder »).
- Une wild card sur « tous » : Passe ≈ 40 min ; ne pas interrompre.
