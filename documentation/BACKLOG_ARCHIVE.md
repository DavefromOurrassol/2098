# Backlog archive — Ourrassol 2098
*Chantiers clos (référence historique — ne pas rouvrir sans raison).
Contrepartie de `BACKLOG_ACTIF.md`, qui référence ce fichier pour le
détail des chantiers terminés. Consulter uniquement pour vérifier si
un point a déjà été traité ou pour retrouver le détail d'une décision
passée — pas besoin de le recharger à chaque session.*

## Historique des consolidations du backlog

*Consolidé le 9 août 2026, à partir de l'ensemble des handoffs/backlogs du
1er août au 9 août 2026. Mis à jour en place le 10 août 2026 (chantier
longueur/qualité des articles générés), le 11 août 2026 en deux temps :
clarté des descriptifs GUI + validation navigateur (session du matin — voir
`HANDOFF_11_AOUT.md`), puis correctifs de bugs réels trouvés en testant les
3 dernières entrées GUI + clôture définitive du chantier de validation
navigateur (session du soir — voir `HANDOFF_11_AOUT_SOIR.md`), et le
12 août 2026 (validation réelle du correctif signature, diagnostic
`annee_debut`/`ancrage_reel` sur les événements + nouveau chantier de
cohérence événements custom — voir `HANDOFF_12_AOUT.md`), et le
13 août 2026 (chantier "dimension temporelle pour la génération
automatique" codé et validé en dry-run réel, confirmation en injection
réelle du chantier de cohérence événements custom du 12 août, bug
`evenement_cle` trouvé et corrigé — voir `HANDOFF_13_AOUT.md`), et le
14 août 2026 (session dense : recherche exhaustive dans l'archive complète
ayant retrouvé 4 chantiers tombés du radar sans clôture formelle, fusion du
doublon d'entité Arctic, nettoyage des wikilinks `test_durcissement`,
clôture des 4 reliquats du 7 août, correctif de la cause racine de
l'encodage portugais cassé dans les slugs (+ migration de 2 cas réels sur
le vault), filtre dur `acteurs_hint_count` enfin appliqué, déduplication de
`detect_registre_leakage()`, correctif du refresh GUI `--force` sur le
panneau localisation (3 causes, 3 fichiers), et identification d'un
chantier substantiel non résolu (`forces_attractives`/`forces_repulsives`,
contenu réel du vault jamais exploité par le pipeline) — voir
`HANDOFF_14_AOUT.md`), et le 15 août 2026 (chantier `forces_attractives`/
`forces_repulsives` mené à son terme : décision de source de vérité,
câblage `loader.py`/`prompt_builder.py`, et trois correctifs découverts et
validés en cours de route — consigne d'équilibre attractif/répulsif,
correction de la rotation d'instances (récurrence anormale de l'entité
`terminal_kharg_data_haven`), consigne de couverture des variables
pilotes ; correctif du nom réel du gabarit entité (`entity_template.md`,
pas `entite_template.md`) et déplacement vers `/templates` ; décision et
création de l'entité "Les Veilleurs des Nappes Phréatiques", avec audit et
correction de 4 autres fiches déjà touchées par la même catégorie
invalide — voir `HANDOFF_15_AOUT.md`), et le 16 août 2026 (chantier
"injection matricielle" mené sur les trois types d'injection custom :
câblage de l'impact chiffré sur variables pour les instances custom
(`impact_sur_variables`/`propagation_via_matrice`, plafond dérivé de
`impact_systemique_global`), extension du même mécanisme aux signaux
faibles (plafond fixe `MAX_DELTA_SIGNAL=10`, `annee_injection`/`duree`
dérivés de `date_bascule`), et nouveau contrôle de cohérence section 7 ↔
section 12 intégré à `validate.py` — voir `HANDOFF_16_AOUT.md`), et le
17 août 2026 (chantier "instances manquantes — audit et comblement" :
nouveau script `audit_instances_manquantes.py` créé, corrigé à deux
reprises après de vrais faux positifs trouvés en conditions réelles sur
le vault, puis intégré au GUI ; 19 trous de couverture initiaux
ramenés à 1 seul restant après diagnostic complet — dont la suppression
propre de l'entité de test résiduelle "Le Cartographe Silencieux" (19
juin 2026, jamais générée, dupliquée dans `entites_custom/
processed.yaml`) — et 13 instances effectivement régénérées ; nouveau
point mineur ouvert au passage, erreur de localisation sur
`gelecek_meclisi_policy_reform` — voir `HANDOFF_17_AOUT.md`), et le
18-19 août 2026 (diagnostic complet du slug de zone `istanbul` inconnu
sur `gelecek_meclisi_policy_reform`, nouveau script `promote_ville.py`
conçu et livré, chantier clos avec `validate.py` à 0 erreur/0
avertissement — première fois depuis le début de l'investigation ;
activation de `constrained_variables` dans le prompt (Option A) ;
découverte du bloc `simulation` jamais consommé en aval, documentée
comme nouveau chantier P22 nécessitant une session de conception dédiée
— voir `HANDOFF_19_AOUT.md`), une session du 20 août 2026 sans handoff
rédigé (P22 câblé dans `snapshot.py` : `volatility`/`tipping_point_risk`/
`systemic_criticality` rendus opérationnels avec logique de non-
régression, décision confirmée a posteriori le 21 août — trou de
traçabilité comblé rétroactivement dans `HANDOFF_21_AOUT.md`), et le
21 août 2026 (clôture du chantier retry longueur sur 25 articles post-
mécanisme réels, 100% de succès ; correctif du risque structurel
Partie 3 — garantie d'inclusion des instances custom dans
`filtered_instances`, `loader.py` ; ménage complet du vault en 5
catégories ; P20 Phase A codée et validée en conditions réelles sur 2
batches — voir `HANDOFF_21_AOUT.md`), et le 21 août 2026 (soir,
poursuite de séance : P20 Phases B et C codées et livrées
`generate_images.py`, `image_credit`, placeholders, garde-fou de
troncature `image_alt`, consigne `image_prompt` sujet nommé ; champs
GUI `a_une_photo`/`image_credit`/`photo_policy` sur `generate.py`/
`generate_series.py` ; débogage réel en conditions live avec David
révélant le piège de redémarrage Flask sur `photo_policy`, un nouveau
symptôme P25 (signature en pied d'article après un `---`), et la
décision du vocabulaire de tags accumulé/réutilisé — deux nouveaux
chantiers ouverts, tags et rétro-application sur les articles déjà
existants, aucun des deux codé, séance interrompue en plein débogage
— voir `HANDOFF_21_AOUT.md`, section "soir").
Mis à jour le 23 septembre 2026 : clôture des chantiers #2 (Overlays +
améliorations Carte), #2bis (Refonte architecture Carte), #4 (reliquats
Doublons pays-entier) et S11 (entrée périmée) ; ligne en double
"Journaux oraux, orateurs itinérants" supprimée — voir
`HANDOFF_23_SEPTEMBRE.md`. Mis à jour le 25 septembre 2026 : clôture de
#4 (zones suspectes), S13 (`assign_pays`) et S15.1 (Ergo-Wian/NAT), première
passe de l'audit du lore sur les 6 scénarios — voir
`HANDOFF_25_SEPTEMBRE.md`. Mis à jour le 28 septembre 2026 : chantier
« Veille signaux faibles » ouvert et clos (chaîne web + livres par API +
onglet de tri), correctifs de la veille état du monde — voir
`HANDOFF_28_SEPTEMBRE.md`. Mis à jour le 29 septembre 2026 : S21 options 1
(recherche web par API, non retenue après essai) et 2 (lecture des flux
RSS, en service) closes — voir `HANDOFF_29_SEPTEMBRE.md`.*

---

# PARTIE 4 — CHANTIERS CLOS (référence historique — ne pas rouvrir sans raison)

Regroupés par nom de chantier stable, avec date de clôture, pour éviter
qu'une future session ne les rouvre par erreur faute de contexte.

| Chantier | Clos le | Résumé |
|---|---|---|
| **P8 — 426 fiches `officialise_minimal`** | 27 juin | Traité intégralement, preuve dans les fiches elles-mêmes. |
| **`noeud_mnemos_pannonie`** | 14 juillet | P23, absorbé par `check_origine_reelle_coherence.py`. |
| **P18 — cohérence `routes_dashboard.py`** | 13 juillet | — |
| **P24 étape C** | 1er août | Absorbé par `chantiers_geographie.yaml`. |
| **Onglet GUI "Chantiers"** | 26 juillet → 1er août | Livré et testé en réel ; granularité "appliquer un seul chantier" ajoutée le 1er août. |
| **Bug dashboard (entrée fantôme instances)** | 2 août | `instance_template.md` compté à tort comme 711e instance — corrigé. |
| **Panneau Revue vide** | 2 août | Deux causes cumulées corrigées (`sort_keys=False`, sources `entites_custom`/`signaux_custom` jamais lues). |
| **`trace_injection.py`** | 2 août | Nouvel outil de traçabilité, livré et testé en réel. |
| **Mode "Forcer un élément"** | 2 août | Refonte majeure de `generate.py`, 7 bugs trouvés et corrigés en conditions réelles. |
| **Plafonnement événements/géographie** | 3 août | Testé en conditions réelles, 2 bugs annexes corrigés (badge `[FORCÉ]`, zone manquante). |
| **Revalidation mode Semi-guidé** | 3 août | Les 7 champs du bug §3.7 confirmés appliqués ; bug annexe `metadata["longueur"]` trouvé (→ a mené au chantier "Dérive du LLM sur la longueur réelle des articles" ci-dessous, clos le 10 août). |
| **Audit de complétude snapshot/variables** | 3 août | 4 pertes de contenu narratif trouvées et corrigées. |
| **Test de charge Semi-guidé à 6 entités** | 4 août | 58 948 caractères mesurés, structurellement borné. A débouché sur le chantier alliances/oppositions ci-dessous. |
| **Chantier alliances/oppositions** | 4-5 août | 356→0 fiche vide sur 426, réciprocité automatisée, root cause corrigée à la source (`enrich_minimal.py`), validation durcie partiellement, découverte et correction annexe de 284 fiches sans `statut` (vault à 710/710 cohérent). |
| **146 conflits de réciprocité alliances/oppositions** | 7 août | Règle "opposition prioritaire" implémentée et appliquée, 2 bugs découverts et corrigés (écrasement multi-conflits, rapports jamais réinitialisés), intégrée en continu à `enrich_minimal.py`, GUI mis à jour. |
| **`fix_alliances_oppositions.py` absent du GUI** | 7 août | Résolu par l'intégration GUI du chantier ci-dessus. |
| **Documentation `depends_on`** | 8 août | Fausse alerte — vérifié en détail, le mécanisme était déjà correctement décrit. Rien à corriger. |
| **Chantier `annee_debut`** | 8 août | 477 fiches bloquées à 2026 corrigées, outil de veille construit (`etat_du_monde_reel.md` + export/import), chantier de robustesse `ancrage_reel` mené en parallèle (bande graduée 10 ans), run `--all` confirmé par un passage à vide. |
| **`ancrage_reel` / traçabilité graduée** | 8 août | Ouvert et refermé dans la même session, 5 itérations de test réel. |
| **Statut de `generate_instances.py`** | 9 août | Confirmé **actif**, usage distinct de `create_entities_and_instances.py` (backfill vs création). Voir Partie 1 point 3 (documentation à corriger dans le manuel) pour le suivi resté ouvert. |
| **Factorisation `instance_generation_common.py`** | 9 août | ~20 fonctions dupliquées entre `generate_instances.py` et `create_entities_and_instances.py` unifiées en un seul module. 3 bugs de divergence réels corrigés au passage (`call_claude_json`, `validate_instance`, `MAX_TOKENS`). Détail complet : `USER_MANUAL_COMPLET.md` §1. |
| **Chantier `trajectoire`** | 9 août | Fusion `etat_temporel`+`age_historique` en un axe unique + `est_clandestin` séparé. 710 fiches migrées via `migrate_trajectoire.py` (nouveau script, mécanique, aucun appel LLM), `validate.py` recalibré (bug C4 corrigé au passage), GUI mis à jour (menu `État`/`Clandestin` dans `create_entities`), `audit_etat_temporel_fin.py` adapté. Détail complet : `USER_MANUAL_COMPLET.md` §3bis. |
| **Chantier `annee_fin`** | 9 août | 28 fiches à trajectoire terminale sans date de fin corrigées (`fix_annee_fin_manquant.py`, nouveau script, ancré sur le registre du scénario). 27/28 directement, 1 cas résistant résolu par renforcement du prompt + filet de sécurité de plafonnement automatique ajouté au script. Concentration sur 2041/2061/2057 vérifiée légitime (jalons de rupture réels du registre, pas une convergence artificielle). Vérifié par `audit_etat_temporel_fin.py` (0% d'incohérence) et `validate.py` (0 erreur). |
| **Décision `type_relation_dominante`** | 9 août | Fausse alerte — en réalité déjà décidé et implémenté le 7 août (`prompt_builder.py`, `build_entities_context()`), jamais retiré du backlog dans les sessions suivantes. Affiché en ligne dédiée par entité avec période (`annee_debut`–`annee_fin`) ; garde-fou anti-fabrication confirmé suffisant (consigne générale "ne les contredis pas" du bloc entités, pas de mécanisme dédié nécessaire). |
| **`metadata["longueur"]` réutilisé en aval ?** | 9 août | Vérifié : oui, écrit de façon permanente dans le frontmatter par `api.py` ET `generate_manual.py` (traçabilité), mais jamais relu par aucun script (`trace_injection.py` lit `scenario`/`date_publication`/`titre`, jamais `longueur`) — impact purement cosmétique. **Correction rétroactive abandonnée** : la reconstruction resterait ambiguë (catégories `FORMAT_LONGUEUR` qui se chevauchent) et rien en aval n'en dépend fonctionnellement. Nouvel outil créé pour mesurer sans corriger : `audit_longueur_articles.py` (lecture seule, section GUI Validation) — 3 itérations en session pour arriver à un diagnostic fiable (v1 : bug de correspondance catégorie/plage, 100% faux positifs ; v2 : parsing direct de la plage textuelle, 64,5% mais mélangeait deux causes différentes ; v3 : distingue Cas A [vrai signal] de Cas B [divergence format/longueur]) — chiffre final fiable : **70,4% (19/27 analysables)**, a mené au chantier "Dérive du LLM sur la longueur réelle des articles" ci-dessous. |
| **Bug d'accent `FORMAT_LONGUEUR` (`brève`/`éditorial`/`réflexif`)** | 9 août | Trouvé en creusant le point ci-dessus (les 4 articles `format: brève` retombaient tous sur le filet de secours générique "300 à 500 mots" au lieu de leur vraie plage "200 à 400 mots"). Cause : `FORMAT_LONGUEUR` (`prompt_builder.py`) ne couvrait que les orthographes sans accent, alors que `VALID_FORMATS` (`validate.py`) accepte explicitement les deux orthographes pour `breve`/`brève`, `editorial`/`éditorial`, `reflexif`/`réflexif`. Corrigé : les 3 variantes accentuées ajoutées à `FORMAT_LONGUEUR`, un seul dict module-level donc correctif appliqué aux deux points d'usage (`build_journalistic_brief()`, `build_prompt()`) automatiquement. Vérifié fonctionnellement (les 3 nouvelles clés mappent bien vers la même plage que leur équivalent sans accent). Aucune correction rétroactive des articles déjà publiés avec ce défaut (même décision que le point ci-dessus — cosmétique, non consommé en aval). |
| **Dérive du LLM sur la longueur réelle des articles** | 10 août | Diagnostic complet : consigne de longueur isolée dans le prompt, jamais reprise dans le bloc final avant génération, aucune validation post-génération. Renforcement du prompt seul testé **insuffisant** (94,4% d'incohérence sur un batch isolé, pire que la référence du 9 août, biais net vers le dépassement) — mécanisme de retry automatique ajouté à la place : écart > 40% de la borne dépassée → un seul essai supplémentaire, avec rappel chiffré de l'écart mesuré (pas de boucle, résultat du 2e essai accepté quoi qu'il arrive). Nouveaux champs frontmatter `mots_reels`/`retry_longueur` pour la traçabilité. **Testé en conditions réelles sur 12 articles** : 3 retries déclenchés, tous améliorés ; aucun faux négatif sur les 9 non retentés. Détail complet : `USER_MANUAL_COMPLET.md` §2ter. Validation à plus grande échelle en suivi : Partie 1 point 1. |
| **Date fictive jamais transmise au LLM** | 10 août | La date calculée par `generate.py`/`generate_series.py` pour espacer une série ne servait qu'au nom de fichier, jamais envoyée au LLM (consigne "une date crédible en 2098", totalement libre) — d'où la convergence observée vers une date quasi unique sur plusieurs articles, et l'incohérence systématique entre date du nom de fichier et date affichée dans l'article. Corrigé dans `prompt_builder.py` (`build_journalistic_brief()`) : la date est transmise explicitement, avec instruction de la reprendre telle quelle. Testé en conditions réelles : 12/12 articles cohérents. Détail complet : `USER_MANUAL_COMPLET.md` §2ter. |
| **Signature absente ou incohérente (2 itérations)** | 10 août, itération 2 validée le 12 août | Root cause : `get_journal_profile()` ne peuple le nom de journaliste curaté que sur 1 des 3 chemins de résolution du profil éditorial — sur les 2 autres, l'instruction de signature était purement absente du prompt, laissant le LLM libre de signer ou non. Itération 1 : signature toujours instruite, format unifié "Nom — Journal". Testé en conditions réelles : 12/12 articles signés (contre présence aléatoire avant), mais position incohérente (haut/bas) et 1 doublon trouvés. Itération 2 (même jour, après clarification des usages réels de la presse en ligne) : position fixée en haut sous la date, "une seule fois" renforcé en interdiction stricte de répétition. **Validée en conditions réelles le 12 août** : un run `generate.py` avec une zone valide (`geneve_bunker_institutions`, débloqué par le correctif `zones_hier_journal` du 11 août soir) a confirmé une signature unique, toujours immédiatement sous la date. Détail complet : `USER_MANUAL_COMPLET.md` §2ter. |
| **Accent supprimé dans le nom de fichier (`fvrier` au lieu de `février`)** | 10 août | `build_article_filename()` (`api.py`) : la regex de nettoyage du slug de date ne reconnaissait que les lettres non accentuées, supprimant silencieusement tout accent au lieu de le translittérer. Corrigé via `unicodedata.normalize()` avant filtrage. Testé en conditions réelles sur 12 articles : confirmé corrigé. Détail complet : `USER_MANUAL_COMPLET.md` §2ter. |
| **Dossier de sortie des articles de série ignoré** | 10 août | `save_article()` (`api.py`) écrivait toujours à la racine de `articles/`, sans jamais lire `config["output"]["dossier"]` — `generate_series.py`/`generate_manual.py` construisaient pourtant ce chemin et y écrivaient leur `_index.md`, orphelin des articles qu'il indexe. Corrigé : `save_article()` lit désormais ce champ. Vérifié sur les 3 cas de figure (série, unité, config sans bloc `output`). Testé en conditions réelles : les 12 articles du batch de test se sont bien retrouvés dans `articles/policy_reform/`. Détail complet : `USER_MANUAL_COMPLET.md` §2ter. |
| **Scan non récursif de `trace_injection.py`/`audit_longueur_articles.py`** | 10 août | Effet de bord du correctif précédent : ces deux outils scannaient `articles/` à plat (`os.listdir`/`glob` non récursif) — sans correction, ils seraient devenus aveugles à tout article généré en série/manuel une fois rangé en sous-dossier. Corrigés en scan récursif (`os.walk` / `glob("**/*.md")`), `_index.md` explicitement ignoré par l'audit. `audit_longueur_articles.py` testé en conditions réelles (43 fichiers retrouvés, racine + sous-dossier). `trace_injection.py` testé en isolation seulement, pas en conditions réelles. Détail complet : `USER_MANUAL_COMPLET.md` §2ter. |
| **Gap de documentation — `state/event_relevance_usage.json` absent de l'inventaire** | 10 août | Pas un bug : mécanisme de rotation à mémoire des événements custom existant depuis le 2 août (`loader.py`, `select_relevant_events()`), simplement jamais documenté dans `USER_MANUAL_COMPLET.md` ni intégré au protocole de nettoyage post-test. Découvert en nettoyant un test de génération réelle (fichier non suivi par Git, donc non restauré par `git checkout`). Manuel et protocole de test corrigés en conséquence (§0, §2, §2ter). |
| **Clarté des descriptifs GUI + sortie `trace_injection.py`** | 11 août (matin) | David a commencé la validation navigateur du GUI, signalant au fil du test 3 descriptifs jugés trop techniques : `fix_annee_debut_placeholder` (descriptif principal), `trace_injection` (descriptif principal), `fix_alliances_oppositions` (descriptif principal + 7 options + 2 libellés de rapports) — tous reformulés en retirant le jargon d'implémentation (chemins de fichiers bruts, "passe LLM", "rétroactif" sans explication) tout en conservant le vocabulaire propre au projet (variables, scénarios, entités, alliances). Correctif de lisibilité appliqué en plus directement à la sortie de `trace_injection.py` (`_rendre_markdown()`) suite à un exemple réel fourni par David : type technique brut remplacé par un libellé lisible, statut d'origine reformulé, échelle d'impact explicite, listes d'alliances/oppositions enfin lisibles (suffixe de scénario retiré quand non ambigu, snake_case converti en texte normal). **10 entrées validées en conditions réelles et marquées `gui_verified: true`** : les 4 audits, les 2 entrées de veille, `trace_injection`, `fix_annee_debut_placeholder`, `fix_alliances_oppositions`, `generate`. Détail complet : `USER_MANUAL_COMPLET.md` §7 (addendum du 11 août) et §2. |
| **Clarté suite des descriptifs GUI (11 août, session soir)** | 11 août (soir) | Revue systématique des 28 entrées de `scripts_config.json` pour repérer le jargon d'implémentation restant, au-delà des 3 déjà traitées le matin. **17 changements appliqués** : 8 descriptifs principaux (`enrich_minimal`, `zoning_topdown_test`, `reparenter_sous_zones_orphelines`, `scan_geographie_complet`, `audit_dates_instances`, `audit_etat_temporel_fin`, `audit_longueur_articles`, `audit_type_relation_dominante` — retrait de notes de développeur datées, de noms de fichiers internes type `frontmatter`/`loader.py`, d'historique de bugs non pertinent pour l'utilisateur) + 9 changements au niveau des options (dev-log daté retiré sur `--forcer-scenarios`/`--ancrage-temporel` ×2, nom de fichier brut retiré sur `--update`/`--slug` (undo_custom), jargon "N1"/"cache"/"additif" clarifié, libellés de choix techniques bruts d'`undo_custom --type` rendus lisibles). Vérifié par diff programmatique à chaque étape : 14 entrées touchées au total, aucune autre altérée. |
| **Test navigateur des entrées GUI modifiées** | 11 août (soir) | **Chantier définitivement clos.** Les 3 dernières entrées (`create_entities`, `enrich_minimal`, `generate_instances`) testées en conditions réelles. `create_entities` : cycle complet testé (auto-suggest → custom → cycle post-injection), 2 bugs de code réels trouvés et corrigés en cours de route (voir lignes dédiées ci-dessous). `enrich_minimal` : testé, résultat vide (0 fiche `officialise_minimal` restante) — cohérent avec le chantier P8 clos depuis le 27 juin, comportement attendu. `generate_instances` : exercé comme dépendance du cycle post-injection du test `create_entities` (pas cliqué directement via son propre bouton GUI, mais comportement du script confirmé fonctionnel en conditions réelles). Les 28 entrées du panneau GUI sont désormais **toutes** `gui_verified: true`. Détail des bugs trouvés en testant : voir les 5 lignes suivantes de ce tableau. |
| **Crash EOFError en création d'entités (mode auto-suggest/auto, GUI)** | 11 août (soir) | En testant `create_entities` (mode auto-suggest) depuis le GUI : `EOFError: EOF when reading a line` sur un `input()` non protégé dans `run_auto_suggest_mode()` (`create_entities_and_instances.py`) — même bug que celui corrigé le 11 juillet sur `--mode`, jamais étendu aux deux sous-questions de ce mode (nombre d'idées, scénario ciblé) ni à celles du mode `auto` (nombre d'entités, catégorie imposée). **4 `input()` protégés** par `sys.stdin.isatty()` : hors terminal interactif (GUI/cron), retombe directement sur la valeur par défaut déjà prévue dans le code plutôt que de planter. **Bug de type corrigé au passage** : `scenario_filter` était traité comme une chaîne simple dans le repli interactif, alors que tout le reste du script (`step_auto_suggest_entities`, `args.scenario` en `nargs="+"`) le traite comme une liste — un scénario tapé en CLI pur aurait été itéré caractère par caractère. Corrigé (`scenario_filter = [scenario_raw]`). Testé en conditions réelles : mode auto-suggest relancé après correctif, plus de crash, 5 idées générées avec succès. |
| **Silence sur rejet `category`/`scenario_ref` invalide (mode custom)** | 11 août (soir) | Trouvé en traitant la queue générée par le test ci-dessus : une entité ("Les Veilleurs des Nappes Phréatiques") disparaissait du log sans aucun message après son en-tête `=== Nom ===`, alors que `needs_review.yaml` contenait bien la raison (`category invalide : 'mouvement'`, hallucination du LLM auto-suggest malgré la contrainte de prompt). Cause : `process_custom_idea()` retournait directement sur ces deux rejets précoces sans jamais imprimer, contrairement à tous les autres cas d'échec de la fonction (archétype, instance) qui affichent toujours leur motif. Corrigé : `print(f"  ✗ Rejetée : {reason}")` ajouté sur les deux cas (`category`, `scenario_ref`). |
| **`queue.yaml` écrasé par un panneau caché (`saveOpenConfigForms`, GUI)** | 11 août (soir) | Un run `create_entities` en mode auto-suggest avait bien écrit 5 idées dans `entites_custom/queue.yaml` (confirmé par le log), mais le fichier était retrouvé vide juste après. Cause : `saveOpenConfigForms()` (`app.js`, ajoutée le 31 juillet pour un autre bug) sauvegarde tout panneau `.yaml-form-panel` présent dans `#form-body` avant de lancer un script — mais un panneau `config_fields_mode` (ex. le formulaire Custom de `create_entities`, réservé à ce mode) reste dans le DOM même caché par un autre mode actif (`updateModeOnlyVisibility()` ne fait que du `display:none`, jamais un retrait du DOM). Le panneau Custom, resté ouvert/vu plus tôt dans la session et jamais rempli, a donc été sauvegardé vide par-dessus le fichier qu'auto-suggest venait d'écrire. Corrigé : `saveOpenConfigForms()` ignore désormais tout panneau dont le mode déclaré ne correspond pas à l'onglet actif au moment du clic Lancer — même logique que `updateModeOnlyVisibility()`. Affecte potentiellement aussi `inject_events`/`inject_signals` (même mécanisme `config_fields_mode`), non vérifié spécifiquement. |
| **Placeholder cassé + réapparition d'une saisie ancienne (champ Angle, `generate.py`)** | 11 août (soir) | Deux causes distinctes derrière le même symptôme ("Angle : romuva la nouvelle religion en europe" réapparaissant dans le récapitulatif malgré un champ vide à l'écran). **(1) Bug JS réel** : `renderOption()` fixait `inp.placeholder = opt.label` au lieu de `opt.placeholder` — le texte d'exemple ("ex : focus sur les réfugiés climatiques") ne s'affichait jamais, remplacé par le libellé du champ. Corrigé, `autocomplete="off"` ajouté en prévention sur tous les champs texte générés (empêche une resucée future du navigateur, bien que ce n'était pas la cause ici). **(2) Reliquat `config.yaml`** : un champ vide dans le formulaire GUI n'envoie tout simplement pas le flag CLI correspondant (`collectArgs()`, comportement voulu) — le mode Semi-guidé retombe alors sur `config.yaml` comme base, qui gardait `angle_specifique: romuva la nouvelle religion en europe` depuis un test d'il y a plusieurs semaines, jamais nettoyé depuis. Pas un bug de code : `config.yaml` ligne 44 vidée manuellement par David (`sed -i '.bak' '44s/.*/  angle_specifique: /' config.yaml`), confirmé résolu. |
| **`--zone-slug` proposait des sous-zones sans journal (`generate.py`, Semi-guidé)** | 11 août (soir) | Repéré en testant la génération d'article : `zone_slug invalide : 'archives_neutres_geneve' n'existe pas dans journaux.yaml pour breakdown/pro_pouvoir`, alors que cette zone existe bien dans `geographie/breakdown.md` — mais en tant que sous-zone niveau 2 (`parent: geneve_bunker_institutions`). `journaux.yaml` n'a jamais qu'une entrée par zone niveau 1 ; le menu `--zone-slug` (type `zones_hier`) listait toutes les zones tous niveaux confondus sans filtrer sur la présence réelle d'un journal, laissant l'échec se produire seulement au lancement (`validate_config_semi_guide()`) plutôt que d'empêcher la sélection en amont. **Corrigé sans casser les usages légitimes de la hiérarchie complète** (`zone_hint` sur `create_entities`/`inject_events`, qui veut délibérément pouvoir cibler une sous-zone précise) : nouveau type `zones_hier_journal` (`app.py`, fonction `_zones_avec_journal()`) qui filtre sur le contenu réel de `journaux.yaml` (`data[scenario][ligne]['zones']`, union des deux lignes éditoriales) plutôt que de supposer "niveau 1 = a un journal". `--zone-slug` de `generate.py` bascule sur ce nouveau type dans `scripts_config.json`, description mise à jour en conséquence. `zones_hier` (l'ancien type) reste inchangé et utilisé tel quel par `zone_hint`. Vérifié par test unitaire local avant livraison : `geneve_bunker_institutions` passe le filtre, `archives_neutres_geneve` non. **Confirmé en conditions réelles le 12 août** — a servi de base au test de validation de la signature (voir ligne dédiée ci-dessus). |
| **Diagnostic `annee_debut`/`ancrage_reel` sur les événements** | 12 août | Question ouverte depuis le 8 août. Mené sur `inject_custom_events.py`, `fix_annee_debut_placeholder.py`, `loader.py`, et un dépouillement réel de `registre_evenements.md` (53 événements custom, tous scénarios). Conclusions : structure de date différente des instances (champ `date` unique, pas de bande `annee_debut`/`annee_fin`) ; aucune dérive de concentration observée (pic max 11% sur une seule année — 2041/2044/2047 à 6/53 chacun — contre 22% pour les instances avant correctif ; seulement 2/53 événements en 2026, pas de blocage comparable au bug des 477 fiches d'instances) ; **mais aucun mécanisme d'ancrage réel n'existait avant cette session**, ni en mode auto ni en mode custom (`inject_custom_events.py` ne chargeait jamais `etat_du_monde_reel.md`, contrairement à la génération d'instances), et `analyze_vault_coverage()` (couverture auto des événements) n'a — comme `analyze_entity_coverage()` côté entités — aucune dimension temporelle (a élargi la portée du point Partie 1 #2 aux événements, pas seulement aux entités). **Décision prise** : pas de mécanisme lourd type `ancrage_reel` des instances (bande graduée + anti-recyclage par shingle-matching) pour les événements — un enrichissement de contexte suffit, voir ligne "Cohérence événements custom" ci-dessous. |
| **Cohérence événements custom / vault, registre, géographie, état du monde** | 12 août | Nouveau chantier, demandé par David suite au diagnostic ci-dessus, sur `inject_custom_events.py` — couvre les deux modes (auto n'écrit que dans `queue.yaml`, l'injection réelle passe toujours par le mode custom via `process_idea()`, donc un seul point de code modifié couvre les deux). Trois changements : (1) import de `load_etat_monde_reel()`/`load_scenario_timeline_summary()` depuis `instance_generation_common.py` — réutilisation, aucune duplication ; (2) deux nouveaux blocs de contexte dans le prompt de développement d'événement (`## CHRONOLOGIE RÉELLE DU SCÉNARIO`, `## ÉTAT DU MONDE RÉEL`) plus une règle explicite de cohérence, en particulier pour une date proche dans le temps ; (3) validation mécanique de `zone_hint` contre `load_all_zones_event(scenario)`, refaite à **chaque itération** de la boucle scénarios (initiale et retry) — zone invalide pour ce scénario → avertissement + repli sur "libre". Décision délibérée de ne PAS ajouter de garde-fou mécanique bloquant sur le chevauchement thématique du registre (enrichissement de contexte seulement) — cohérent avec la pratique du projet de ne pas construire de mécanique de calibration pour un problème non observé (53 événements seulement, risque de mauvaise calibration comme vécu sur le chantier longueur du 10 août). **Testé en conditions réelles (dry-run, qui appelle le LLM pour de vrai — voir piège transversal du 31 juillet)** sur une queue de 5 idées ciblées : date proche 2028 (ancrage réel confirmé dans `note_coherence`), zone invalide (warning déclenché), zone valide (silence, zone utilisée), contrôle date lointaine (non-régression), et surtout **le même `zone_hint` sur deux scénarios différents** — validé silencieusement sur `eco_communalism`, warning déclenché sur `breakdown` où la zone n'existe pas, preuve que la revalidation se refait bien à chaque itération de la boucle plutôt qu'une seule fois en amont ; ce dernier cas a aussi déclenché un vrai retry de validation, confirmant que le zone_hint validé (pas la version brute) est bien réutilisé sur le retry. **Non testé en injection réelle (non dry-run)** — chemin d'écriture non modifié par ce correctif, risque jugé faible. Détail complet : `USER_MANUAL_COMPLET.md` §2, section `inject_custom_events.py`. |
| **Panneau Revue — slug/scénario/détail vides sur entités et signaux** | 12 août | Signalé par David sur une entrée réelle (`Les Veilleurs des Nappes Phréatiques` affichée `(entité)` / `—` / `—`). Cause : `_read_needs_review_yaml()` (`app.py`), parseur YAML maison ligne par ligne construit pour le format événements/enrichissement — le correctif du 2 août avait fait apparaître les sources `entites_custom`/`signaux_custom` dans le panneau sans jamais leur apprendre à lire leurs propres champs (`idea.nom`, `idea.scenario_ref`, `reason:` à plat, structure différente du format d'origine). **Deux correctifs** : (1) reconnaissance de `nom:`/`scenario_ref:`/`reason:`, avec déséchappement naïf des quotes doublées YAML — testé directement contre le vrai fichier de David ; (2) suite à sa question sur la couverture des 3 pipelines, trouvaille d'un second trou touchant entités/événements/signaux identiquement : le repli générique sur exception imprévue des 3 scripts d'injection écrit une clé `error:` **scalaire singulière**, jamais reconnue (seule la forme plurielle `errors:`/liste l'était) — corrigé de la même façon, testé avec un cas simulé. **Confirmé en conditions réelles dans le navigateur** sur l'entrée de David — les 3 colonnes s'affichent désormais correctement. Détail complet : `USER_MANUAL_COMPLET.md` §7. |
| **Cohérence événements custom — confirmation en injection réelle (non dry-run)** | 13 août | Suivi léger laissé ouvert le 12 août (chantier lui-même déjà clos ce jour-là — voir ligne ci-dessus dans le tableau du 12 août). Queue de 5 cas rejouée en conditions réelles (pas dry-run) : `zone_invalide_test` et `multi_scenario_zone_test`/`breakdown` ont déclenché le warning `zone_hint` attendu (revalidation par scénario confirmée en réel, pas seulement en dry-run) ; `escalade_sahel_2028_test` et `zone_valide_test` injectés au premier essai ; `controle_date_lointaine_test` a échoué 3/3 (root cause distincte, voir ligne dédiée ci-dessous). Deux événements réels hors queue de test (`revolution_travail_sahel_numerique`, `greve_generale_corridors_eurasiens`) injectés avec succès sur tous leurs scénarios cibles, retries sur acteurs fonctionnant comme prévu. `validate.py` : 0 erreur, 10 avertissements, base valide. Écriture disque du chantier du 12 août définitivement confirmée fonctionnelle. |
| **Dimension temporelle pour la génération automatique** | 13 août | Chantier backlog Partie 1 (ex-point 2), esquissé le 8 août, portée élargie aux événements le 12 août, codé le 13 août. Choix de granularité tranché avec David : **bandes larges** (proche 2026-2035 / moyen 2036-2060 / lointain 2061-2098) pour le signal envoyé au LLM à l'étape auto-suggest/auto — actionnable, peu de bruit sur un vault encore modeste — et **année exacte** conservée en interne pour la détection de concentration (même granularité que celle qui avait révélé 22% sur 2041 côté instances avant le correctif `annee_fin`). Nouvelles fonctions partagées dans `instance_generation_common.py` : `TEMPORAL_BANDS`, `compute_temporal_distribution()`, `format_temporal_summary()`, `format_concentration_warnings()` (seuil de concentration : 12% du total, seulement si l'échantillon atteint 15 — sous ce seuil jugé trop bruité pour être actionnable). Appliqué symétriquement dans `analyze_entity_coverage()` (`annee_debut`) et `analyze_vault_coverage()` (`date`), résumés de prompt enrichis d'une section "Distribution temporelle actuelle" + avertissement de concentration vault-entier, consignes des deux prompts auto-suggest mises à jour (compenser les bandes sous-représentées, éviter les années sur-concentrées, et pour toute proposition proche de 2026-2035 privilégier une idée rattachable à une dynamique réelle documentée plutôt qu'une date arbitraire — l'ancrage précis restant fait à l'étape de développement, déjà en place). Testé : fonctions helper validées unitairement (bandes correctement regroupées, seuil de bruit respecté, concentration détectée à 44%/20%/16% sur un cas simulé) ; **validé par David en dry-run réel** sur le vault. Injection réelle non spécifiquement retestée pour ce chantier (le mécanisme ne touche que la sélection/le prompt, pas le chemin d'écriture). `inject_custom_signals.py` vérifié sans dimension temporelle (aucun champ `annee_debut`/`date`) — non concerné, cohérent avec l'architecture du vault. |
| **Bug `evenement_cle` — année exigée en fin de phrase (jamais respecté par le LLM)** | 13 août | Trouvé en rejouant la queue de test en conditions réelles (voir ligne ci-dessus) : `controle_date_lointaine_test` a épuisé ses 3 essais de retry sans jamais être injecté, la validation rejetant systématiquement `evenement_cle` malgré une année bien présente — le LLM produit invariablement le format `"2091 : L'Europe unifie l'horloge..."` (année en tête), alors que `validate_instance()` n'acceptait qu'une année en toute fin de chaîne (`re.search(r"(\d{4})\s*$", ...)`). Le message de retry ne précisait pas *où* replacer l'année, d'où 3 échecs identiques sans convergence. Vérifié que la position de l'année dans `evenement_cle` n'a aucune fonction technique en aval (`date` est stockée séparément dans sa propre colonne du registre par `regenerate_registre_with_event()`, et `load_scenario_timeline_summary()` préfixe de toute façon sa propre date à l'affichage) — la contrainte de position était une pure convention sans nécessité. **Corrigé** : regex assouplie (`re.search(r"\b(\d{4})\b", ...)`, année acceptée n'importe où), prompt et exemple JSON mis à jour en cohérence (ne plus demander une "année finale" que la validation n'exige plus), message d'erreur reformulé. **Confirmé en conditions réelles** : `controle_date_lointaine_test` relancé avec la même idée d'origine (retrouvée dans `needs_review.yaml`, où le champ `idea` complet était bien préservé malgré la disparition de `queue.yaml`, vidée par design à chaque run) — injecté au premier essai, `validate.py` toujours propre (0 erreur, 10 avertissements inchangés). |
| **Documentation à corriger (chantier `trajectoire`)** | 14 août | Point 2 du backlog du 13 août — vérifié déjà appliqué dans `USER_MANUAL_COMPLET.md` (§1 et §6, tous deux datés "corrigé le 9 août 2026"). Fermé sans travail supplémentaire, juste une vérification avant de lancer un chantier qui n'en était plus un. |
| **P16 — `zone_hint` documenté dans `QUEUE_TEMPLATE`** | 14 août | Retrouvé via recherche exhaustive dans l'archive (décidé le 11 juillet, jamais fait, disparu du backlog sans clôture après le 2 août). `create_entities_and_instances.py` le documentait déjà — seul `inject_custom_events.py` avait l'oubli, corrigé (ajout de l'entrée dans le bloc CHAMPS du `QUEUE_TEMPLATE` + exemple JSON). `inject_custom_signals.py` confirmé hors scope. Risque d'écrasement identifié avant de coder : `save_queue_with_template()` réécrit tout `queue.yaml` depuis la constante Python à chaque vidage — d'où l'édition du `.py`, jamais du `.yaml` directement. |
| **Doublon d'entité `arctic_passage_authority` / `autorite_passage_arctique`** | 14 août | Diagnostic confirmé : vrai doublon généré automatiquement par `extract_phantom_slugs.py` (`entites_custom/processed.yaml` contient 3 entrées `_slug_fantome_original`/`_slug_corrige` le prouvant) — un slug fantôme détecté sans entité correspondante (probablement une référence de zone géographique) a généré une entité indépendante, sans savoir qu'`arctic_passage_authority` existait déjà pour la même institution. Champs `zone:` et l'entrée `geographie/breakdown.md:2278` identifiés comme un chantier séparé (référence géographique, pas d'entité) et volontairement non touchés. **Script `fix_arctic_passage_duplicate.py` livré** (réutilisable) : 17 fiches migrées, 34 références alliance/opposition réécrites, puis `undo_custom.py --generalisation yes --execute` (archétype fantôme + instance supprimés, `_entities_list.json` nettoyé). `validate.py` final : 0 erreur. |
| **Wikilinks cassés `test_durcissement_policy_reform`** | 14 août | 7 fiches `policy_reform` référençaient encore une fiche supprimée (résidu du 8 août), une ligne bullet identique par fiche. **Script `fix_test_durcissement_wikilinks.py` livré** (réutilisable pour tout futur cas similaire) : 7 lignes retirées sur 7 fiches. `validate.py` final : 0 erreur, 0 avertissement. |
| **Quatre reliquats de la consolidation du 7 août** | 14 août | Les 4 sous-points traités d'un coup. (1) Redéploiement des correctifs du 2 août (`routes_dashboard.py`, panneau Revue, Groenland) : confirmé de facto via usage réel documenté (bug trouvé le 12 août sur le panneau Revue, preuve d'utilisation post-livraison) — fermé sans action. (2) `instance_template.md` : confirmé par David déjà déplacé vers `/templates` ; vérifié qu'aucun autre script n'a de dépendance sur son emplacement dans `instances/` — les filtres existants deviennent inertes, pas cassés. (3) Limite panneau Revue (slug générique) : vérifié dans le code réel d'`app.py` que c'était déjà corrigé le 12 août (branches `nom:`/`scenario_ref:`/`reason:` ajoutées à `_read_needs_review_yaml()`, non documenté dans le manuel jusqu'ici) — tracé à la main sur un vrai extrait `needs_review.yaml`, confirmé fonctionnel. (4) Discipline de rédaction du backlog : non-actionnable, vigilance continue notée. |
| **Fichiers parasites `generator/` (incident du 5 août)** | 14 août | David a relancé la commande de vérification fournie le 11 août : aucun fichier trouvé, déjà propre. Fermé, rien à faire. |
| **Encodage portugais cassé dans certains slugs** | 14 août | Retrouvé via recherche exhaustive dans l'archive (noté le 8 août, jamais traité). Cause racine identifiée avec précision : `slugify()` utilisait une table d'accents français en dur au lieu d'une normalisation Unicode générique — tout accent non-français (portugais, espagnol...) tombait dans le `re.sub` générique et devenait `_`. Trois fichiers touchés et corrigés, identiques mot pour mot : `create_entities_and_instances.py`, `create_entity.py` (legacy), `officialize_alliances.py` (actif). Correctif : normalisation Unicode NFD (même principe que `_fold()` déjà existant dans `gui/app.py`), testé sur portugais/français/espagnol/allemand. **Audit du vault** (`audit_broken_slugs.py` livré, réutilisable, lecture seule) : 590 entités auditées, 18 candidats, 2 vrais cas confirmés (`rede_paulista_de_distribuic_o_algor_tmica`, `frente_sert_o_livre`), 15 faux positifs (raccourcissements volontaires de slug), 1 artefact du script (`entity_template.md`, voir Partie 2 — nom réel corrigé le 15 août, la doc disait à tort "entite_template.md" en français ; erreur reproduite dans une première version du filtre, corrigée aussi le 15 août). **Migration des 2 cas exécutée** (`rename_broken_slugs.py` livré, réutilisable) : 11 fichiers renommés, 322 références réécrites dans 141 fiches, `documentation/` explicitement exclu (historique, jamais réécrit). `validate.py` final : 0 erreur. |
| **`acteurs_hint_count` (P15) non plafonné en filtre dur** | 14 août | Diagnostic précis : la valeur était calculée et bornée (1-4) mais jamais transmise à `step2_develop_instance()` ni utilisée par `validate_instance()` — calculée puis jetée sans effet, contrairement à `variables_hint_count` qui a une vraie troncature. **Corrigé** : nouvelle fonction `truncate_actors()` dans `inject_custom_events.py`, appliquée à l'essai initial et à chaque retry, même schéma que la troncature `variables` (hints préservés en priorité). Testé unitairement (3 cas). Pas encore confirmé en conditions réelles — laissé en validation au fil de l'eau, comme le point #1 du backlog. |
| **Duplication `detect_registre_leakage()`** | 14 août | La fonction et deux fonctions dépendantes (`_read_registre_text()`, `_normalize_for_matching()`) existaient en double entre `instance_generation_common.py` (module partagé) et `fix_annee_debut_placeholder.py` (copie indépendante) — divergence purement cosmétique constatée (docstrings, style), aucune divergence fonctionnelle. **Corrigé** : `fix_annee_debut_placeholder.py` importe désormais les trois fonctions depuis le module partagé, variable de cache locale devenue inutile retirée. Prévient une future divergence silencieuse, même pattern que celui ayant causé de vraies erreurs avant la factorisation de juillet/août. |
| **GUI — `--force` du panneau localisation ne rafraîchissait pas le menu** | 14 août | Diagnostic en trois causes distinctes, sur trois fichiers. (1) `scripts_config.json` : le champ `--slug` d'`extract_localisation` n'avait aucune déclaration `slug_extra_params` reliant son contenu à `--force` — corrigé, ajout de `{"force": "--force"}`, vérifié par diff programmatique qu'aucune autre entrée n'a été touchée. (2) `app.js` : `lireValeurChamp()` lisait `.value` au lieu de `.checked` sur les checkboxes — une checkbox sans attribut `value` explicite renvoie toujours `"on"` quel que soit son état. Corrigé. (3) `app.py` : la route `/api/slugs` ne lisait ni ne transmettait jamais le paramètre `force` au sous-processus `extract_localisation.py --scan-pending`, même une fois envoyé par le frontend. Corrigé. Vérifié séparément que `extract_localisation.py` respectait déjà correctement `--force` en interne (`collect_fiches()`) — aucun correctif nécessaire côté script. **Testé et confirmé en navigateur réel par David.** |
| **Artefact `audit_broken_slugs.py` — gabarit non filtré du rapport** | 15 août | Fix initial appliqué avec le mauvais nom (`entite_template.md`, français, jamais présent sur disque) — corrigé après vérification directe du vault (`find . -iname "*entite*template*"` infructueux, `find . -iname "*template*"` révélant le vrai nom `entity_template.md`, en anglais). Filtre corrigé dans `audit_broken_slugs.py`. **Déplacement du gabarit** décidé dans la foulée (cohérent avec `instance_template.md` déjà présent dans `/templates`) : `entites/entity_template.md` → `templates/entity_template.md`, exécuté par David (`git mv`). Vérification en amont avant déplacement : grep exhaustif du projet ne trouvant aucune référence codée en dur au fichier par nom, mais révélant que `gui/routes_dashboard.py` (`len(list(entites_dir.glob("*.md")))`, total du dashboard) et `generator/generate_instances.py` (chargement de "toutes les fiches entites/\*.md") listaient `entites/` sans filtrer le gabarit — donc potentiellement affectés silencieusement avant le déplacement, corrigés de facto par celui-ci sans toucher à leur code. **Confirmé après déplacement** : `validate.py` post-déplacement montre 589 entités chargées (vs 590 avant), cohérent avec la sortie du gabarit du dossier compté. Le filtre resté dans `audit_broken_slugs.py` est désormais un no-op inoffensif (le fichier n'étant plus dans `entites/`, plus jamais scanné) — pas retiré, sans urgence. |
| **`forces_attractives`/`forces_repulsives` — décision de conception + câblage** | 15 août | Chantier prioritaire de la session, en trois temps. **(1) Décision de contenu** : analyse comparative des 12 fiches `variables/*.md` (script Python, comptage + recoupement des deux sections candidates) — section 3 (`Dynamique interne`, snake_case) systématiquement plus riche (4-8 items) que section 4 (`Structure causale`, 1-5 items, parfois en `snake_case` cassé sur 2 fiches) et quasi-toujours un sous-ensemble reformulé de celle-ci. **Décision de David : section 3 comme source de vérité unique**, section 4 ignorée. **(2) Développement** : nouveau parseur `_extract_forces_from_body()` dans `loader.py` (même convention que `_extract_indicateurs_from_body()`), câblé dans `load_variable()` ; `build_variables_context()` (`prompt_builder.py`) affiche désormais les 4 premiers items de chaque liste par variable détaillée. Testé unitairement contre les 12 fiches réelles (comptages exacts confirmés) puis en génération réelle (prompt Flask inspecté, forces bien présentes et correctement limitées à 4 items). **(3) Trois problèmes découverts et corrigés en cours de validation réelle**, chacun re-testé sur au moins une génération après correctif : *(a)* déséquilibre systématique répulsif/attractif (3/3 premiers tests : 0 trace de forces attractives, malgré une consigne de pilotage v1 descriptive) — consigne resserrée en contrainte concrète et actionnable ("au moins un fait/acteur/citation illustrant une force attractive sur l'ensemble de l'article", portée clarifiée après question de David pour éviter une lecture "une par variable" trop lourde) ; confirmée fonctionnelle sur test réel (Opération Baraka, article `breakdown`). *(b)* Récurrence anormale de l'entité `terminal_kharg_data_haven` comme sujet principal sur 4/4 générations consécutives, deux scénarios différents — diagnostic exact du mécanisme (`filter_instances_for_thematique()` dans `loader.py` : score structurellement avantageux via `impact_systemique_global` élevé + recoupement constant avec les zones de la thématique `actualites_a_la_une`, jamais départagé par la rotation à mémoire qui ne joue que sur l'égalité de score stricte). Corrigé par élargissement de la notion d'ex-aequo (`_score_bucket()`, tolérance relative au score max du lot plutôt qu'égalité absolue, évite un effet de bord d'arrondi identifié en testant) — testé sur cas synthétiques (recul de 15/15 à 4/15 sur un écart réaliste, tout en préservant 15/15 sur un écart réellement dominant) puis confirmé en conditions réelles sur `eco_communalism` (2 usages déjà enregistrés). *(c)* `climat_environnement_global` totalement absente du texte sur 5/5 générations malgré vérification qu'elle était bien dans le top `MAX_VARIABLES_DETAIL` (6) à chaque fois — donc pas un problème de troncature côté code, le LLM reçoit la donnée en détail mais ne la mobilise pas (probablement un effet de position/priorité narrative de la thématique, `climat_environnement_global` toujours en position 5-6 sur 6). Nouvelle consigne de couverture minimale des variables pilotes (tag `[VARIABLE PILOTE]`, une résonance minimale exigée par variable, portée clarifiée pour ne pas exiger une couverture exhaustive des forces précises). Premier test après ce 3e correctif positif (article `breakdown`, résonance climatique obtenue pour la première fois en 6 articles) — un seul échantillon, à confirmer sur plusieurs générations futures. **Considéré terminé par David** en fin de session, avec cette réserve de confirmation dans la durée. |
| **"Les Veilleurs des Nappes Phréatiques" — décision tranchée et entité créée** | 15 août | Décision en tout début de session : corriger et créer (pas d'abandon). Diagnostic préalable avant correction : `category: mouvement` absent de `VALID_CATEGORIES` (`create_entities_and_instances.py`) — `organisation` retenue comme catégorie de repli la plus proche, après vérification que le champ `category` n'est utilisé nulle part dans `prompt_builder.py` (aucune influence sur le contenu narratif généré, seulement une étiquette de classification interne). **Audit élargi avant correction** : 4 autres fiches déjà présentes dans `entites/*.md` avec la même catégorie invalide (`coalition_vivant`, `collectifs_du_seuil`, `internationale_travailleurs_augmentes`, `mouvement_racines_vivantes`) — dette historique antérieure au garde-fou actuel (aucun champ `date_generation`, suggérant une origine du socle initial de juin 2026), sans lien avec une faille de couverture active du pipeline. Corrigées en lot (`sed`), confirmé par `validate.py` (0 erreur, 0 avertissement, disparition des 4 warnings "catégorie invalide"). **Idée elle-même** : `needs_review.yaml` corrigé (`category: mouvement` → `organisation`), remis en file via `requeue_needs_review.py`, entité créée via `create_entities_and_instances.py --mode custom`. Cycle post-injection complet exécuté automatiquement (`extract_localisation` → `review_localisation --auto-resolve` → `validate.py`) : 5/6 instances créées avec succès (breakdown, fortress_world, new_sustainability, policy_reform, reference), localisations résolues (3 directes, 2 ambiguës auto-résolues, 0 review manuelle restante). **1 instance en échec** : `eco_communalism` (le `scenario_ref` d'origine de l'idée) — garde-fou `ancrage_reel` a correctement bloqué une hallucination du LLM (citation d'un événement fictif du registre du scénario comme fait réel de 2026). **1 avertissement mineur** sur l'instance `reference` : alliance filtrée pointant vers un slug invalide (`reseau_des_capteurs_citoyens_reference`, probablement une entité inventée par le LLM sans existence réelle dans le vault). `validate.py` final : 0 erreur, 0 avertissement (590 entités, 737 instances). **Reste en attente pour une prochaine session** : retenter la génération de l'instance `eco_communalism`. |
| **Injection matricielle — instances/entités custom (`impact_sur_variables`)** | 16 août | Objectif de David : que les trois types d'injection custom (entités/instances, événements — déjà opérationnel —, signaux faibles) puissent réellement faire évoluer le `level` des variables, pas seulement les influencer narrativement. Côté instances : `injection.type` restait toujours `canonique` avec bloc `impact_sur_variables` vide dans les trois scripts qui écrivent des fiches instance (`instance_generation_common.py`, `generate_entities.py`, `officialize_alliances.py`) — `apply_custom_injections()` (`snapshot.py`) existait déjà côté consommation mais n'était jamais alimenté. **Plafond du delta** : dérivé de `impact_systemique_global × 5` (0-25) plutôt qu'une constante fixe comme les événements (25) — réutilise un jugement de magnitude déjà écrit sur la fiche plutôt que d'en introduire un second potentiellement incohérent, et borne l'empilement multi-variables (une instance influence souvent 3-5 variables). Câblage limité au mode `custom` de `create_entities_and_instances.py` (idée utilisateur explicite) — modes `auto`/`auto-suggest` et `generate_instances.py` non touchés, comportement canonique inchangé. **Deux bugs trouvés et corrigés en testant en conditions réelles (test réel complet, 6 scénarios, "Gelecek Meclisi")** : (1) Mistral ne respecte pas toujours la position racine demandée pour `propagation_via_matrice`/`contexte_injection` dans le JSON — les duplique par variable dans `impact_sur_variables`, parfois sans jamais les mettre au niveau racine du tout (2 scénarios sur 6 sans champ racine) — corrigé par un filet de sécurité dans `write_instance_file()` (dérivation depuis les valeurs par entrée si le champ racine est absent) en plus d'un resserrement du prompt ; (2) `contexte_injection` écrit en scalaire YAML brut sur une ligne au lieu d'un bloc replié `>` comme les autres champs texte — un simple `" : "` dans le texte (quasi systématique en français) cassait le parsing YAML de **toute la fiche**, avec repli silencieux sur des valeurs par défaut pour `trajectoire`/`annee_debut`/`impact_local`/etc., et `injection.type` ne valant plus jamais `custom` (donc aucune propagation, silencieusement). Trouvé via un test GUI réel (mode Forcer) où "Perturbations custom actives" ne montrait aucune ligne pour l'instance testée. **Validé de bout en bout après correctifs** : 6 fiches régénérées, YAML parse propre sur les 6, plafond respecté (aucun dépassement sur 18 impacts), et confirmation finale par les logs `snapshot.py` en conditions réelles (`[snapshot] Injection custom 'Meclis des Futurs Fragmentés' (an 2047, 51 ans d'effet)`, 3 deltas appliqués conformes à la fiche). Un article réel a été généré et sauvegardé pendant ce test (non prévu comme définitif, coût API réel engagé). |
| **Injection matricielle — signaux faibles (`impact_sur_variables`)** | 16 août | Extension du même mécanisme aux signaux faibles, avec une architecture différente des instances : un signal cible une seule variable par appel LLM (contrairement aux instances qui balaient plusieurs `variables_influencees`), et chaque scénario a déjà sa propre fenêtre temporelle (`date_bascule`) — `annee_injection`/`duree` sont donc dérivés automatiquement de cette fenêtre plutôt que redemandés au LLM. **Plafond fixe `MAX_DELTA_SIGNAL = 10`** (pas dérivé d'un score comme les instances, les signaux n'ont pas de champ `impact_*` équivalent) — délibérément bas, cohérent avec la sémantique "signal faible". `propagation_via_matrice` recommandé à `false` par défaut dans le prompt. **Stockage** : nouveau bloc `impact_sur_variables` dans la fiche d'audit `signaux_custom/{slug}.md` (corps markdown, section dédiée), séparé du bloc `signal_to_state` narratif existant — aucune modification du mécanisme d'écriture déjà testé (registre, anti-collision, section 12). Bloc écrit d'emblée avec `contexte_injection: >` (bloc replié), leçon tirée directement du bug YAML des instances plus haut, jamais reproduit ici. **Nouveau côté chargement** : `loader.load_custom_signals()` (lit le bloc dans le corps markdown, pas le frontmatter) et `snapshot.apply_custom_signals()` (même mécanique que les deux fonctions sœurs, avec une différence structurelle clé : le scénario compte, un signal peut ne couvrir que certains scénarios — testé explicitement qu'aucune modification n'a lieu sur un scénario non couvert). Un bug de fusion trouvé et corrigé avant tout test réel : `event_modifications` aurait été compté deux fois dans le prompt final. **Validé en conditions réelles sans aucun bug supplémentaire trouvé** (contrairement aux instances) : un vrai signal injecté (`decodage_langage_animaux_ia`), YAML parse propre, plafond respecté sur les 6 scénarios (`delta_level: 5` partout), `annee_injection`/`duree` cohérents avec `date_bascule`, chargement et application confirmés par un test direct de la chaîne `loader`→`snapshot`. **Angle mort mineur restant** : ce premier signal réel avait `propagation_via_matrice: false` — la propagation matricielle sur un signal n'a été testée qu'en synthétique, jamais sur un vrai cas avec `via_matrice: true`. |
| **Cohérence section 7 ↔ section 12 des signaux (`validate.py`, 10e section)** | 16 août | Nouveau chantier demandé par David suite à une question sur la fiabilité de la synchronisation section 7 (annotations courtes) / section 12 (bloc `signal_to_state`) des fiches variables — motivée par un incident réel documenté le 26 juillet (signal dupliqué dans `variables/geopolitique_conflits.md` après un crash entre l'écriture de la fiche variable et celle du registre) et des bugs similaires le 27 juillet (annotation sans préfixe, bloc section 12 cassé par `undo_custom.py`). **Approche** : croiser 3 sources indépendantes (section 7, section 12, `variables_cibles` des fiches d'audit `signaux_custom/*.md`, plus le registre en complément) plutôt que faire confiance à une seule — même principe que le fix appliqué à `resolve_signal_variables()` le 26 juillet. Diagnostic uniquement, aucune correction automatique. Intégré comme 10e section de `validate.py` (`validate_signals()`), à la demande explicite de David plutôt qu'un script autonome. **Faux positif massif trouvé et corrigé au premier test réel** : 60 avertissements sur le premier run contre le vrai vault, tous des faux positifs — les signaux du socle initial (juin 2026, antérieurs à l'existence même d'`inject_custom_signals.py`) utilisent un format différent en section 7 (marqueurs de catégorie type `**technological**`/`**social**`, référence `(→ slug)` sans le préfixe `signal_custom:`), que le contrôle traitait à tort comme des signaux custom mal annotés. Corrigé : le croisement 7↔12 ne s'applique désormais qu'aux signaux **prouvés custom** (une fiche d'audit correspondante existe dans `signaux_custom/`) — un signal du socle sans fiche d'audit est ignoré, à raison. **Confirmé sur le vault réel après correctif** : 0 avertissement `[SIGNALS]` sur 10 variables et tous les signaux custom existants (26/27 juillet + ceux du jour) — aucune vraie anomalie de cohérence détectée à ce jour. **Non couvert par ce contrôle** : le nouveau bloc `impact_sur_variables` (delta chiffré, chantier ci-dessus) — vit dans un bloc YAML séparé du `signal_to_state`, pas encore intégré à cette vérification. |
| **Instances manquantes — audit et comblement (`audit_instances_manquantes.py`)** | 17 août | Point de départ : aucun mécanisme persistant pour repérer un échec de génération d'instance sur un scénario isolé (le chemin de code `generate_instances_for_entity()`/`process_entity_scenario()` dans `create_entities_and_instances.py` retourne bien un statut `needs_review` par scénario en cas d'échec, mais l'appelant ne fait qu'incrémenter un compteur `stats["errors"]` sans jamais écrire nulle part QUEL scénario a échoué ni POURQUOI — seul un `print()` console au moment du run le montrait, capturé si le run passait par le GUI dans un fichier plat sous `gui/logs/`, jamais relu ni centralisé). **Nouveau script `audit_instances_manquantes.py`** (lecture seule, aucun appel LLM, même esprit que `trace_injection.py`/`audit_broken_slugs.py`) : compare pour chaque entité `scenarios_instances` (fiche entité) aux fichiers réels d'`instances/`, classe chaque trou en 3 catégories — désaccord de slug probable / entité entière suspecte / échec ponctuel probable — avec recherche best-effort du motif dans `gui/logs/*.log` (parsing du bloc `=== {nom} ===` puis de la ligne `{scenario}... ✗` et des lignes de raison `     - ...` qui suivent). **Deux itérations de correction après de vrais faux positifs trouvés en conditions réelles sur le vault** : (1) la passe de détection floue (difflib) sur les noms de fichiers comparait le suffixe `_scenario.md` inclus, gonflant artificiellement la similarité entre deux entités totalement sans rapport partageant juste ce suffixe (cas réel : `nexcore` vs `nexus_biosyn`, 0.42 de similarité réelle sur le nom mais 0.79 avec le suffixe partagé — 3 des 4 "faux positifs de slug" du premier run réel étaient en fait des faux positifs de CE mécanisme) — retirée du chemin de reclassification automatique, conservée uniquement comme indice faible non déterministe annoté en note (`piste_nommage_incertaine`), jamais utilisée pour déplacer un trou d'une catégorie à l'autre ; (2) le seuil de classification "entité suspecte" basé sur une proportion cassait sur les entités à peu de scénarios prévus (`Les Gardiens des Nœuds Hybrides`, 1 seul scénario prévu, son unique instance manquante = 100% à tort classée "majorité manquante") — corrigé par un seuil absolu (`--seuil-absolu`, défaut 3 scénarios manquants) combiné à la proportion (`--seuil-suspect`, défaut 0.5, ignoré si le total prévu est trop petit). **19 trous initiaux sur le premier run réel**, investigués un par un via `grep` dans `documentation/Old/`, `entites_custom/processed.yaml` et `entites_custom/queue.yaml` : 2 faux positifs de détection retirés par les correctifs ci-dessus, 2 entités classées "suspectes" toutes deux datées du 19 juin 2026 (avant même l'existence du garde-fou `ancrage_reel`, donc sans rapport avec lui) — l'une (`institut_des_seuils_demographiques`) confirmée comme un vrai trou de couverture legacy (aucune trace `custom_source`, probablement mode `auto`), l'autre (`le_cartographe_silencieux`) identifiée comme une entité de test résiduelle (voir chantier séparé ci-dessous). **13 instances confirmées relançables régénérées** avec succès (`generate_instances.py --entity ... --scenario ...`) : Réseau des Cartographes des Zones Grises, Assemblée des Territoires ×2, Coalition du Vivant, Consortium des Pêcheries Autonomes du Grand Nord, NexCore, Les Gardiens des Nœuds Hybrides, Institut des Seuils Démographiques ×6. Un cas isolé (`institut_des_seuils_demographiques`/`new_sustainability`) manqué dans le premier lot de commandes fournies (oubli, pas un échec), rattrapé et confirmé au second passage de l'audit depuis le GUI. **Intégré au GUI** (section `validation`, `scripts_config.json`), rapport affiché dans le panneau de review (`documentation/need_action/instances_manquantes.md`), confirmé fonctionnel en conditions réelles par David — `gui_verified: true`. `validate.py` final : 0 erreur, 1 avertissement (inchangé — `gelecek_meclisi_policy_reform`, voir Partie 1 point 8, découvert en marge de ce chantier). Point de reprise du 16 août (`eco_communalism`/"Les Veilleurs des Nappes Phréatiques") : n'apparaît plus dans l'audit exhaustif du 17 août — couverture complète confirmée pour cette entité, sans qu'on ait pu déterminer si elle a été générée entre les deux sessions ou si le constat initial du 16 août portait sur un état déjà résolu depuis. |
| **"Le Cartographe Silencieux" — suppression d'une entité de test résiduelle** | 17 août | Trouvé en investiguant le chantier ci-dessus (0/6 scénarios présents, classée "entité entière suspecte" par l'audit). Recherche dans `documentation/Old/` (handoffs et manuels archivés) et dans les fichiers custom réels : aucune mention en dehors d'un commentaire `# EXEMPLE :` dans l'en-tête de documentation d'`entites_custom/queue.yaml`, illustrant le format attendu d'une idée à écrire à la main — **exactement le nom, le rôle et l'`etat` de l'exemple copié mot pour mot**, avec `source: idee_2026-06`, cohérent avec l'origine du projet début juin 2026. `entites_custom/processed.yaml` contenait deux blocs `status: injected` complets et distincts pour cette même idée (deux appels LLM réels, deux `description_complete`/`tension_fondamentale` différentes) — signe d'une relance manuelle après un premier échec silencieux, elle-même restée sans effet. **Décision de David : supprimer** (pas de conservation). Vérifié au préalable qu'aucune autre fiche du vault (`entites/`, `instances/`, `evenements/`) ne référençait ce slug — suppression sans risque de casser une référence croisée. **Étapes réalisées** : sauvegarde (`documentation/need_action/backup_suppression_cartographe_silencieux/`), suppression de la fiche `entites/le_cartographe_silencieux.md`, retrait de l'entrée `_entities_list.json` (592→591), retrait des 2 blocs dupliqués de `processed.yaml`. **Un correctif supplémentaire trouvé en vérifiant le résultat** : une édition manuelle intermédiaire de `processed.yaml` avait laissé une ligne orpheline (`- status: injected` sans aucun champ `idea`/`slug` en dessous, entrée YAML incomplète mais syntaxiquement valide — risque de `KeyError` pour tout script supposant `idea`/`slug` toujours présents) — détectée par un script de vérification dédié (un seul orphelin trouvé sur 201 entrées scannées), retirée. `validate.py` confirmé stable après coup (0 erreur, 1 avertissement — inchangé). |
| **Localisation — slug de zone `istanbul` inconnu (`gelecek_meclisi_policy_reform`) + nouvel outil `promote_ville.py`** | 18-19 août | Point de départ (17 août) : `[VALIDATION ÉCHOUÉE] slug zone inconnu : 'istanbul'` sur `gelecek_meclisi_policy_reform` (`policy_reform`). **Diagnostic en plusieurs temps** : (1) aucun slug `istanbul` dans `geographie/policy_reform.md`, ni candidat par nom (espace_eurasiatique, union_technocratique_eurasiatique_territoire — cette dernière exclue, `origine_reelle` = Russie/Chine/Kazakhstan, sans rapport) ; (2) `zones_pays.json` confirme qu'aucune zone `istanbul` n'existe nulle part, même en `reference` (Turquie → `zone_moyen_orient_golfe` en `policy_reform`, `turquie_eurasie_moyen_orient` en `reference`) ; (3) trouvé dans `geographie/reference.md` comme simple `lieu_emblematique` de `turquie_eurasie_moyen_orient` ("Istanbul (siège de la Ligue des Détroits)"), jamais une zone à part entière — le LLM avait halluciné un slug de zone depuis un nom de ville cité dans le texte narratif de l'instance (siège du Gelecek Meclisi), sans passer par la résolution réelle pays/ville → zone. **`enrich_geographie_recursive.py --scenario reference --dry-run` testé mais insuffisant** : premier essai en échec (503 Mistral, aléa infrastructure, résolu par simple relance), second essai réussi mais Istanbul non retenue parmi les promotions malgré sa présence en `lieu_emblematique` (arbitrage LLM non déterministe sur un corpus de 62 zones/174 instances/370k caractères) — écrit quand même (les autres sous-zones proposées restent utiles). **Nouveau script `promote_ville.py` conçu et livré** : injection ciblée d'une ville sur un ou plusieurs scénarios (`--all` par défaut), détection en 3 cas avant toute création (zone déjà exploitable / `lieu_emblematique` non exploitable nécessitant promotion forcée / mention narrative seule ou rien), résolution pays réel via LLM avec confirmation, résolution du parent le plus précis toujours tentée (`zones_pays.json` puis arbitrage LLM entre zone-pays niveau 1 et sous-zones existantes), réutilisation intégrale des fonctions de validation d'`enrich_geographie_recursive.py` (`validate_zone`, `resolve_parents_and_levels`, `clean_sources`, `clean_zone_relations`, `dedupe_promoted_lieux`), slug toujours imposé (jamais laissé au LLM). **Deux bugs trouvés et corrigés en dry-run réel** : `type_entite: 'ville'` proposé par le LLM alors que `TYPE_ENTITE_REELLE` n'accepte que `pays/etat_federe/province/region_administrative/autre` (corrigé par prompt + filet de sécurité mécanique, normalisation automatique vers `autre`) ; log excessivement verbeux (`write_geographie_file` imprime tout le fichier reconstruit en dry-run, hérité d'`enrich_geographie_recursive.py` où c'est adapté mais pas ici — contourné côté `promote_ville.py`, plus un flag `--quiet` masquant les lignes `[llm]` de `llm_client.py` sans le modifier). **Exécuté en réel sur `policy_reform` + `reference`** : zone `istanbul` créée sur les deux scénarios, dédoublonnage réussi sur `reference` (`lieu_emblematique` retiré de `turquie_eurasie_moyen_orient` au moment de la promotion). **Clôture complète** : `extract_localisation.py --scenario policy_reform --slug gelecek_meclisi_policy_reform` a résolu correctement `zone: istanbul` (la fiche n'avait en réalité jamais eu de bloc `localisation` du tout — l'erreur d'origine provenait de l'étape d'extraction, jamais persistée). `validate.py` final : **0 erreur, 0 avertissement** — première fois depuis le début de cette investigation. |
| **`constrained_variables` — activation dans le prompt (Option A)** | 19 août | Trouvé en nettoyant la Partie 2 (listé comme point mineur "calculé, jamais affiché dans le prompt" depuis le 14 août) — David a précisé l'intention d'origine : une variable contrainte n'est pas une valeur figée ni un état défavorable, mais une **limite structurelle sur l'espace des trajectoires accessibles** dans le scénario (distinction moteur/contrainte/conséquence). Vérifié sur le vault réel : rempli sur les 6 scénarios, 3 variables distinctes par scénario, jamais un vestige de schéma — vrai trou fonctionnel, pas un point mineur. **Option A retenue** (direction de la borne déduite du contexte narratif déjà transmis, pas encodée explicitement dans le frontmatter — plus simple que l'Option B, encodage explicite `{variable, direction_interdite}`, mise de côté). **Câblage dans `build_variables_context()` (`prompt_builder.py`)** : `constrained_variables` du snapshot ajouté à l'ordre de priorité, nouveau tag `[VARIABLE CONTRAINTE]` (priorité d'affichage PRINCIPALE > PILOTE > CONTRAINTE), nouvelle consigne dédiée reprenant fidèlement la distinction de David avec exemple concret. Testé unitairement avec données simulées (tag et consigne confirmés présents). **Validé en conditions réelles sur 2 générations complètes** (`fortress_world`, variable contrainte `demographie_mobilite_humaine`) : tag et consigne bien injectés dans le vrai prompt (confirmé sur le prompt brut du premier essai) ; deux articles générés (`religion_spiritualite` puis `actualites_a_la_une`) sans aucune contradiction de la borne, mais aussi sans mise en tension réelle (la thématique n'obligeait pas le LLM à se prononcer sur la mobilité humaine — validation positive mais faible, notée explicitement). **Aucune régression observée** sur la couverture des variables pilotes ni la qualité narrative des deux articles. **Considéré suffisant par David**, clos pour la prod — test plus discriminant (thématique société/démographie) resté non fait, à envisager si un doute apparaît sur un futur batch réel. |
| **P22 — Bloc `simulation` rendu opérationnel dans `snapshot.py`** | 20 août | Session sans handoff rédigé — trou de traçabilité comblé rétroactivement le 21 août après que David a confirmé le contenu et le statut validé/fonctionnel. Décision tranchée : `simulation` devient **opérationnel** (pas seulement descriptif). Trois champs câblés avec mapping qualitatif → numérique et valeurs par défaut garantissant la non-régression (toute variable sans bloc `simulation` renseigné se comporte exactement comme avant ce chantier) : `volatility` → `VOLATILITY_DAMPING` module l'amortissement de la propagation matricielle côté variable CIBLE (remplace le facteur fixe 0.5) ; `tipping_point_risk` → `TIPPING_THRESHOLD_ADJUST` abaisse les seuils de détection de tension dans `check_coherence()` (60/70) côté variable qui PORTE le risque ; `systemic_criticality` → `CRITICALITY_MULTIPLIER` (échelle réelle 1-5 vérifiée sur les 12 fiches) multiplie le delta propagé côté variable SOURCE. Nouvelle fonction `_get_simulation_param()` centralise la lecture + repli sur défaut. Câblé dans `check_coherence()`, `apply_custom_injections()`, `apply_custom_events()`, `apply_custom_signals()` (nouveau paramètre `all_variables` sur les quatre). `predictability`/`uncertainty_level` restés hors scope (introduiraient de l'aléa dans un pipeline aujourd'hui déterministe). |
| **Garantie d'inclusion des instances custom dans `filtered_instances` (`loader.py`)** | 21 août | Résolution du risque structurel Partie 3 (identifié le 3 août, jamais rencontré en pratique jusqu'ici). Confirmé par lecture de code que `snapshot.py` applique TOUJOURS les deltas d'une instance custom (`apply_custom_injections()`, liste non filtrée), alors que sa description ne parvient au LLM que si elle survit au même filtrage par pertinence thématique qu'une instance du socle (`filter_instances_for_thematique()`/`select_instances_by_impact()`, plafond `MAX_INSTANCES=6`) — décalage confirmé, pas théorique. **Nouvelle fonction partagée `_select_with_custom_guarantee()`** : toute instance `injection.type == "custom"` obtient une place garantie, même à score de pertinence nul pour la thématique en cours ; si plus de 6 instances custom sont en lice qu'il n'y a d'emplacements, priorité entre elles par score décroissant (édge case non rencontré, vault à zéro instance custom à ce jour) ; emplacements restants disputés par les non-custom via la rotation à mémoire existante, inchangée. **Non-régression garantie et testée** : sans instance custom, comportement strictement identique à avant. Testé sur 6 cas synthétiques (non-régression, score nul garanti, édge case 8 customs pour 6 places, rotation avec `scenario_slug`, mêmes cas sur `select_instances_by_impact()`) — tous passent. **Non testé en conditions réelles** (vault toujours à zéro instance custom à ce jour) — à confirmer à la prochaine injection réelle d'une instance custom, via les logs `[loader] Instance(s) custom garantie(s)...`. |
| **P20 Phase A — enrichissement frontmatter publication web (7 champs)** | 21 août | Relance du chantier P20 (scoping du 12 juillet, en pause depuis). Redécoupé en 3 phases pour distinguer le codable sans nouvelle décision (A) du bloqué sur décision (B, reste ouvert — voir Partie 1 point 9) et du hors scope explicite (C, images). **Phase A livrée** : `slug`/`chapo`/`image_prompt`/`tags` via un bloc `===METADONNEES_PUBLICATION===` demandé au LLM dans le même appel que l'article (Option 1 actée le 12 juillet), extrait et retiré du texte AVANT tout comptage de mots (`_extract_publication_metadata()`, `api.py`) pour ne pas fausser le retry longueur du 10 août — extraction appliquée aussi bien au premier essai qu'au retry. `journaliste_slug` extrait de la signature réelle du corps de l'article (`_extract_byline()`, plus fiable que le profil édition locale pré-calculé, qui peut être vide si le LLM invente son propre nom) — tolère un habillage gras optionnel. `date_evenement` : la date fictive était déjà calculée à chaque génération mais seulement utilisée pour le nom de fichier, jamais persistée — simple ajout. `a_une_photo: false` par défaut (bascule manuelle plus tard, décision du 12 juillet). `_yaml_escape()` ajoutée pour sécuriser l'insertion de texte libre (chapo/image_prompt) dans le frontmatter construit à la main. **Testé sur 2 batches réels de 8 articles (`fortress_world`)** : bloc métadonnées 6/8 puis 8/8 après renforcement de la consigne en contrainte impérative (même traitement que la longueur le 10 août) — considéré clos. `journaliste_slug` 4/8 puis 5/8 — un bug réel corrigé en cours de route (signature en gras non reconnue par le regex initial), le reste relève d'un problème de fond distinct du LLM (signature omise ou mal positionnée), documenté séparément — voir P25, Partie 1 point 10. |
| **Ménage du vault — 5 catégories** | 21 août | Audit complet du vault (72 Mo décompressés) demandé par David, traité catégorie par catégorie avec validation avant chaque action. **(1) Fixtures de test confirmées** : 5 événements de test (`zone_valide_test`, `zone_invalide_test`, `multi_scenario_zone_test`, `escalade_sahel_2028_test`, `controle_date_lointaine_test`) retirés proprement via `undo_custom.py --type event --generalisation yes` (outil déjà existant, pas de nouveau script) — dry-run puis exécution réelle, `validate.py` confirmé à 0 erreur/0 avertissement après coup ; 3 `.bak` orphelins de `test_undo_event` (événement déjà supprimé avant cette session) et `entites_custom/queue_a_regarder.yaml` ("Test Requeue Debug", non référencé par aucun script) supprimés à la main. **(2) Fichiers isolés à la racine** : `diag_slug.py` (script de debug ad hoc du 17 août, remplacé depuis par `audit_instances_manquantes.py`), `europe_occidentale_reconstituee.md` (0 octet, orphelin — coïncidence de nom avec une vraie zone géographique très utilisée ailleurs, sans rapport), `generator.zip` (copie redondante du dossier `generator/` déjà présent en clair) — supprimés. **(3) Fichiers système/IDE** : 18 `.DS_Store`, 2 `__pycache__`, 2 `.code-workspace` mal placés (`gui/`, `evenements_custom/`) supprimés ; `.gitignore` enrichi (`.DS_Store`, `__pycache__/`, `*.pyc` — ne contenait que `.env` auparavant). **(4) Purge `.bak` de plus de 30 jours** : 367 fichiers (4,6 Mo) supprimés après confirmation que David commite régulièrement sur Git (historique déjà capturé séparément) — dry-run par `find -mtime +30` puis suppression réelle. **(5) Archives zip redondantes** : `variables/Archive.zip`, `documentation/Old/Archive.zip`, `documentation/Old/Archive 2.zip` — vérifiées fichier par fichier (100% de recoupement avec le contenu déjà présent en clair) puis supprimées. **Laissé de côté volontairement** : les 34 doublons `*copie*` de `documentation/Old/` (archive historique intentionnelle, utile aux recherches `grep` passées — pas touché sans décision explicite future). |
| **Rétro-application P20 sur les articles déjà existants (`enrich_articles_pre_p20.py`)** | 21 août | 3 niveaux de récupération sur les articles pré-P20 (marqueur absence de `slug`) : mécanique (réutilise les fonctions d'`api.py`), approximation par recoupement texte/entités (`entites_citees`/`zone_principale`), LLM (`chapo`/`tags`/`image_prompt` + `JOURNALISTE` ajouté en cours de route pour trancher personne vs institution). 4 bugs réels trouvés et corrigés (slugs dupliqués, préfixe "Par" capturé, regex `CHAPO:` insensible casse partagé avec la génération live, combinaison `--skip-llm` sans `--dry-run` bloquée activement). Exécuté en réel sur le corpus complet le soir même. |
| **`articles_lies` + tags + institutions à spectre large (`priorite_forcee`, cooldown)** | 22 août | Exécution réelle de `rapprocher_articles.py` confirmée (`tags_reference.yaml` + `articles_lies` vérifiés). Diagnostic institutions à spectre large : pénalité de score conçue puis **invalidée par test synthétique** (défaut mathématique sur cluster à fréquence égale), remplacée par un cooldown dur + exemption de dominance écrasante (`COOLDOWN_STREAK=3`, `DOMINANCE_EXEMPTION_GAP=10.0`) — confirmé en conditions réelles (2 déclenchements observés, cycle complet trigger→expiration→réintégration). Nouveau mécanisme `priorite_forcee` (présence garantie d'une entité) codé, testé création+édition GUI+sélection — 4 bugs GUI trouvés et corrigés (`default` manquant, `optional` vs `required`, `--scenario` non accepté par argparse, `requires_scenario_selected` ajouté pour un piège de perte de sélection au rechargement). |
| **Uniformisation du dossier de sortie `generate.py`** | 22 août | Articles unitaires atterrissaient à la racine `articles/` au lieu de `articles/{scenario}/` comme les séries — comportement conçu ainsi le 10 août (jamais explicité), uniformisé sur demande de David. Non-régression vérifiée sur `trace_injection.py`/`audit_longueur_articles.py` (déjà récursifs, basés sur le frontmatter). |
| **Rotation pondérée des journalistes par séniorité** | 22 août | Remplace la sélection déterministe "premier·ère qui correspond" par un tirage pondéré par `seniorite` + garde-fou anti-oubli (`JOURNALISTE_MAX_ABSENCE_STREAK=5`, non comparatif entre journalistes). `journaux.yaml` enrichi de `seniorite: 1` par défaut sur 1740 journalistes, vérifié sans risque sur les 3 autres scripts consommateurs. Confirmé en conditions réelles le 23 août. |
| **P25 — Fiabilité de la signature journaliste (`journaliste_slug`)** | 23 août | Cause racine : `journaux.yaml` n'a qu'une entrée par zone niveau 1, `_dominant_zone()` pouvait retourner une sous-zone N2/N3 jamais résolue vers son N1 — chemin "LLM invente un nom" déclenché à tort. Nouvelle fonction `_resoudre_zone_n1()` (remontée par `parent`, garde-fou anti-cycle), testée sur 6 cas synthétiques dont le cas réel exact du 12 août. Confirmé à 100% de fiabilité sur 2 scénarios indépendants (`new_sustainability`, `fortress_world`), contre ~25-33% avant. |
| **Dashboard GUI affichant "0 articles" (`routes_dashboard.py`)** | 23 août | Même défaut de scan non récursif déjà corrigé le 10 août ailleurs (`glob("*.md")` → `glob("**/*.md")`), jamais répercuté ici car le fichier vit hors du flux de patches habituel sur `app.py` (extrait le 4 juillet pour cette raison). Vit dans `gui/`, pas `generator/`. Testé sur structure synthétique. |
| **Variété palette/composition + réutilisation signes distinctifs dans `image_prompt`** | 23 août | 3 correctifs cumulés sur la consigne `IMAGE_PROMPT` : variété de palette (23% des articles avaient du vocabulaire "bleu"), réutilisation des `signes_distinctifs` déjà établis (758/758 instances, transmis au LLM depuis le 3 août mais jamais lié à la consigne image), variété de composition (52% des articles avaient "écran"). Testé en conditions réelles : résultat nuancé (60% écran/hologramme sur un batch, mais analyse détaillée montre que la majorité des occurrences restantes concernent des entités dont l'identité EST intrinsèquement numérique — pas un échec du correctif). Considéré fonctionnel, à observer au fil des générations. |
| **Garde-fou retry pour `signes_distinctifs` manquant** | 23 août | Champ non garanti structurellement (suggéré pas requis dans le schéma LLM, repli silencieux, aucune validation) malgré 758/758 de couverture réelle (hasard statistique, pas garantie). Retry unique si vide après premier essai, même principe que le retry de longueur (10 août). Testé synthétique (3 cas) + conditions réelles (non-régression confirmée). En cas d'échec persistant : dégradation gracieuse confirmée, aucun blocage nulle part (`build_entities_context()` omet silencieusement le champ vide, consigne `IMAGE_PROMPT` a déjà un repli explicite). |
| **Outillage complet de couverture des journalistes** | 23 août | Diagnostic (`audit_couverture_journalistes.py`, lecture seule, `--report` ajouté) : 96-98% des combinaisons zone×thématique à un seul journaliste éligible sur la plupart des scénarios — hérité de la conception d'origine de `generate_journaux.py`. `propose_couverture_journalistes.py` (propositions de redistribution, lecture seule). `inject_journaliste_custom.py` (mode manuel avec `--nom`/`--genre`/`--seniorite` optionnels, mode auto avec `--all`/redistribution-ou-création intelligente selon plafond). 3 bugs GUI trouvés et corrigés (`mode_only` jamais respecté par `validateRequiredFields()` ni `collectArgs()` dans `app.js`, convention `--thematiques` corrigée en `nargs="+"`). Mode auto confirmé en conditions réelles sur `fortress_world` seul (396 redistributions + 21 créations, fragilité 96-98%→49%) — 5 scénarios restants et `--all` non testés. Dette technique notée : 3 implémentations indépendantes du même calcul de couverture, non factorisées. |
| **Format `petites_annonces_services`/`meteo` — style + longueur** | 23 août | Deux mécanismes **indépendants** malgré la même thématique déclenchante (David a explicitement clarifié qu'ils ne sont pas liés entre eux). `STYLE_DESCRIPTIONS` (dictionnaire extensible, rapproché par David de P21/oralité) développe `style_journalistique` en consigne structurelle réelle plutôt qu'un mot brut — `utilitaire` et `informatif` développés. `format_fige` (indépendant de P21) : nouveau champ opt-in sur les thématiques dont la longueur ne doit jamais être écrasée par un choix manuel du GUI (`meteo`/`petites_annonces_services`, de vrais genres à forme courte — `actualites_a_la_une` volontairement laissée flexible, priorité éditoriale pas un genre). Logique de priorité longueur centralisée dans `_resoudre_longueur()` (dupliquée avant, même classe de bug que celui du 3 août). **3e occurrence du jour du bug "liste blanche à la lecture"** : `load_thematique()` perdait `format_fige` comme `load_instance()` perdait `garantie_selection`/`priorite_forcee` — corrigé. Confirmé en conditions réelles sur les deux thématiques (`mots_reels: 221` sur `petites_annonces_services` malgré une longueur "analyse" forcée manuellement ; `meteo` "testé et validé" par David). |
| **Doublons de nom complet entre journalistes pro_pouvoir/opposition d'une même zone** | 26-29 août | Trouvé en marge du champ "Forcer un intervenant précis" (P21) : 53 doublons de nom complet exact sur 145 zones existant des deux côtés (~28%), 6 scénarios concernés — collision statistique héritée de la génération d'origine de `journaux.yaml` (deux lignes éditoriales générées indépendamment, même bassin culturel/linguistique par zone). Distinct des noms de famille partagés entre les deux lignes (probablement voulu narrativement, non comptabilisé). David a choisi l'option renommage semi-automatisé par LLM plutôt que laisser tel quel ou renommer à la main. Nouvel outil `fix_doublons_journalistes.py` : toujours le côté opposition renommé (choix arbitraire mais cohérent), nouveau nom généré avec le ton/langue_style de l'édition + validation stricte anti-collision contre tous les noms déjà présents dans la zone (les deux lignes, journalistes et orateurs), sauvegarde horodatée automatique avant toute écriture (`journaux.yaml.backup_AAAAMMJJ_HHMMSS`, ajoutée après une question de David — `save_journaux()` n'a aucun filet natif). **2 bugs trouvés et corrigés en cours de route** : (1) le retry ne se déclenchait qu'en cas de collision de nom, jamais en cas d'échec de parsing JSON, expliquant pourquoi relancer le script entier retombait sur le même échec ; (2) cause probable des échecs de parsing identifiée (guillemets ASCII internes pour un surnom, cassant le JSON strict) — consigne renforcée (guillemets français) + repli par regex ajoutés. Exécuté en 2 passes sur les 53 cas réels (51/53 puis 2/2 après les correctifs, ce dernier confirmé le 29 août) — 53/53 réussis, aucun échec final. Une conclusion hâtive de Claude sur un des 3 premiers cas testés (nom "incohérent") s'est révélée fausse après vérification des vraies données (zone volontairement multiculturelle) — corrigée avant de lancer le lot complet. |
| **Journaux oraux, orateurs itinérants (`type_diffusion`)** *(ex-P21, ancien nommage retiré)* | 25-30 août | Diffusion orale pour les journaux (`type_diffusion`: écrit/oral/mixte). Conception retenue le 23 août : héritage du `ton`/`langue_style` déjà défini par zone dans `journaux.yaml`, plutôt qu'une déclinaison figée par scénario ou ligne éditoriale — seules les règles structurelles universelles de l'oralité (`STYLE_ORAL` : pas de chapô, adresse directe, call-and-response, formules ritualisées) ajoutées par-dessus, opt-in par zone (David seul décide où l'activer). Codé et testé le 25 août : `get_journal_profile()` (routage oral/mixte, sélection pondérée d'orateur·rices dans une nouvelle liste `orateurs` de `journaux.yaml`), `build_system_prompt()`/`build_journalistic_brief()` adaptés (persona, signature orale intégrée à la prose plutôt qu'en byline), champs frontmatter `LIEU_DIFFUSION`/`MODE_RECEPTION`/`duree_estimee`. Premier test réel très concluant sur la forme (call-and-response réels, structure respectée) ; 2 bugs de fond trouvés et corrigés le jour même (`journaliste_slug` vide sur l'oral — corrigé en assignant directement depuis le profil résolu plutôt que par extraction de byline, améliore aussi l'écrit au passage ; `zone_principale` incohérente — bug P20 Phase B révélé par ce test, priorité manuel > auto restaurée). Le 26 août : crash critique `NameError` trouvé et corrigé (touchait toute génération, écrit ou oral, sans rapport direct avec ce chantier) ; plafond `MOTS_MAX_ORAL = 700` (5 min à 140 mots/min) ajouté sur retour de David ; nouveau champ GUI "Forcer un intervenant précis" (liste mêlée journalistes/orateurs, filtrage par ligne/zone/mode/thématique), 3 retours de David tous traités le jour même. Outil de création d'orateurs par LLM `inject_orateur_custom.py` livré le 29 août (3 modes : manuel/auto/convertir), voir entrée séparée ci-dessous pour le détail. Mode mixte testé en conditions réelles le 29 août (6 articles, tirage confirmé non figé, `MOTS_MAX_ORAL` respecté, `STYLE_ORAL` bien suivi) : considéré validé. **Décisions actées à la clôture (30 août)** : la liste `orateurs` dans `journaux.yaml` (même format que `journalistes`) suffit, pas besoin d'une fiche `entites/` dédiée ; signature formatée résiduelle en fin d'article oral acceptée telle quelle, aucun correctif prévu ; champ GUI "Mode de diffusion" confirmé vérifié visuellement dans le navigateur. |
| **Onglet GUI Rédaction — consultation/édition journalistes & orateurs** | 30 août | Nouvel onglet (table filtrable/triable/paginée + panneau de détail au clic), remplace le cadrage initial "intégration GUI de `set_ton_personnel.py`" -- élargi en le discutant à un vrai outil de consultation/édition. Design fixé et codé le même jour : table 50 lignes/page (scénario, ligne, zone, `type_diffusion`, nom, rôle, séniorité, `ton_personnel`), tri par colonne, recherche par nom, filtres serveur (`GET /api/redaction/personnes`). Panneau au clic : nom, rôle, journal, zone, ligne, ton de zone (lecture seule), thématiques *(journalistes)*/communautés desservies *(orateurs, lecture seule)*, séniorité, `ton_personnel`. `ton_personnel` éditable en 2 modes (Généré par IA / Personnalisé), les deux déjà supportés par `set_ton_personnel.py --json` (nouveau flag ajouté ce jour, sortie JSON structurée en plus des print() humains, refusé explicitement avec `--all-manquants`) via `POST /api/redaction/ton_personnel` en sous-processus. **Bug trouvé et corrigé en test réel** : le garde-fou `--overwrite` de `set_ton_personnel.py` n'existait que pour le mode `--all-manquants` -- le mode `--nom` (utilisé par le panneau) écrasait silencieusement sans jamais vérifier le flag, malgré le docstring promettant le contraire ; corrigé pour vérifier `ton_personnel` existant + `--overwrite` dans les deux modes. Portée élargie en cours de session (retour de David) : thématiques et séniorité rendues éditables (décision inverse de celle actée en fin de scoping, `--all-manquants` reste seul en CLI-only) via nouvelle route `POST /api/redaction/champs` (patch YAML direct, pas d'appel LLM, même sauvegarde horodatée que `set_ton_personnel.py`) -- thématiques en chips cliquables (checkbox), séniorité en select 1-5 (plage non documentée, à confirmer si besoin). Liste `THEMATIQUES_CONNUES` (20 valeurs) et plafond indicatif `MAX_THEMATIQUES_PAR_JOURNALISTE = 6` recopiés depuis `inject_journaliste_custom.py` (fourni par David en cours de session) -- affiché comme repère visuel, pas une limite bloquante. 2 bugs UI trouvés et corrigés en test réel : filtres qui se cassaient chacun sur leur propre ligne au lieu de rester groupés label+menu (manque de conteneur flex dédié par filtre) ; panneau qui restait figé sur son dernier contenu après changement de filtre (`refreshRedaction()` ne rafraîchissait jamais le panneau, seulement la table -- corrigé en réconciliant la sélection avec les nouvelles données à chaque fetch). Pagination inaccessible également corrigée (le tableau débordait sans conteneur scrollable dédié, la barre de pagination se retrouvait hors champ). **Validé en conditions réelles par David le 30 août.** `--all-manquants` (rattrapage par lot sur une zone entière) reste volontairement CLI-only, décision reconfirmée -- documenté dans le docstring du script, pas encore répercuté dans `USER_MANUAL_COMPLET.md` §2quater. |
| **`ton_personnel` — nuance personnelle par journaliste/orateur, en cohérence avec le ton de la zone** | 29 août | Nouveau champ opt-in unifié (journalistes ET orateurs -- David a préféré un seul nom plutôt que `ton_personnel`/`style_rhetorique` séparés, ce dernier hérité du scoping P21 du 12 juillet mais jamais branché). `get_journal_profile()` recherche le champ uniquement sur la personne réellement sélectionnée ; `build_system_prompt()` l'ajoute **en complément** du ton de la zone, jamais en remplacement ("EN COHÉRENCE, jamais en contradiction"). Aucune régression : champ absent par défaut sur toutes les entrées existantes. Testé sur 4 cas synthétiques (journaliste/orateur avec/sans le champ) sur le vrai code. Nouvel outil `set_ton_personnel.py` (mode `--nom` pour une personne précise, mode `--all-manquants` pour toute une zone, `--ton-personnel` pour une valeur directe sans LLM, `--overwrite` requis pour remplacer une valeur déjà écrite, sauvegarde horodatée automatique). **3 allers-retours de test réel, chacun ayant révélé un vrai problème corrigé avant validation finale** : (1) premier essai contenait des citations verbatim entre guillemets ET dérivait vers des stéréotypes culturels contemporains (métaphore de machette/soldat sur une zone centrafricaine) — consignes anti-répétition et anti-stéréotype ajoutées (2098 est un monde qui a eu 70 ans pour évoluer différemment du nôtre, ne jamais présumer qu'une origine culturelle implique un trait de caractère) ; (2) le garde-fou anti-guillemets avait un vrai trou (ne détectait que `«»`/`"`, jamais les guillemets simples ASCII, qui sont aussi utilisés pour les apostrophes normales du français — corrigé avec un motif exigeant une PAIRE de guillemets simples entourant 3+ caractères, sans faux positif sur "l'urgence"/"j'ai") ; (3) la consigne "25 mots maximum" seule n'a pas suffi (~42 mots obtenus) — double verrou ajouté : `max_tokens` réduit de 200 à 90 (plafond technique) + validation explicite du nombre de mots avec retry (tolérance à 35). **Résultat final confirmé sur les 3 points simultanément** en conditions réelles : aucune citation, métaphore neutre (forgeron/artisanat, pas de violence), longueur maîtrisée (~27 mots). **Piste de suivi non traitée, notée par David** : les métaphores littéraires ("cadence de forgeron") pourraient être moins fiables à interpréter pour un LLM que des descripteurs directifs concrets (sarcastique, sec, hésitant, confrontant...) -- à tester empiriquement ou à retravailler la consigne pour privilégier le descriptif concret, la métaphore restant un bonus optionnel plutôt que le cœur de la réponse. Décision : reporté, pas traité le 29 août. |
| **Mois de parution (éditions datées) + Promouvoir un événement** | 3 septembre | Scopé le 30 août, conçu/codé le 2 septembre, testé et étendu le 3. Objectif double : progression réelle du monde dans l'année (pas une sélection de sujets plaquée sur un état figé) + continuité narrative entre éditions successives. Terminologie "mois de parution" retenue (David : "édition" ambigu, lu comme "modifier"). **Mécanisme central** : nouveau module `edition_utils.py` (conversion année+mois ↔ date fractionnaire `2098.08`, division par 100 jamais concaténation -- piège de comparaison flottante identifié en conception ; tirage du jour de rédaction dans le mois), registre `state/editions.json` (mois de parution **GLOBAL**, partagé par les 6 scénarios : `edition_active`/`editions_connues`/`historique`, ce dernier distinct du premier -- bug trouvé en testant, `definir_edition_active()` réattribuait le même numéro en avançant plusieurs fois sans générer, corrigé par ce registre séparé). `build_snapshot()` gagne `date_edition` optionnel (rétrocompatible) ; les 3 formules `duree_effet` (`snapshot.py`) remplacent `2098` en dur par cette référence -- bug d'arrondi flottant trouvé et corrigé au passage (`round(duree_effet, 2)` à l'affichage seulement). **Nouveaux outils** : `definir_edition.py` (fixe/avance le mois indépendamment de tout lancement de série, écran GUI dédié "Mois de parution du journal") ; `audit_sujets_edition.py` (liste articles + `custom_events` déjà injectés pour un mois donné, `--json` ajouté le 3 septembre, intégré au GUI section Validation). `generate_series.py`/`generate_manual.py` : `annee_edition`/`mois_edition` optionnels dans `config_series.yaml`, repli sur le mois actif si absents. `generate.py` : lit seul, ne crée/avance jamais (décision explicite de David). Bandeau GUI "Mois de parution" sur les trois écrans de génération (étendu à `generate_series` le 3 septembre, absent du scope initial du 2). Production des `custom_events` : option manuelle retenue (`inject_custom_events.py`, champ `edition_active: true`) plutôt qu'extraction automatique LLM -- jugée trop risquée sans protocole de validation, même raisonnement que l'exclusion du mode auto sur `ton_personnel`. **Extension "Promouvoir un événement" (3 septembre, demande de David)** : écran GUI (section "Entités & événements — création", pas un onglet top-level) listant les articles du mois par scénario -- sélection pré-remplit un formulaire d'événement custom (id/description/zone_hint/acteurs_hint suggérés depuis l'article) -- et lance l'injection **directement** pour cette seule idée, sans passer par `queue.yaml` : nouveau mode `inject_custom_events.py --idea '<json>' --json` (réutilise `process_idea()` tel quel), nouvelles routes `GET /api/edition/articles` et `POST /api/edition/injecter_evenement` (timeout 240s, plusieurs appels LLM possibles par scénario). **Mécanisme de reprise dans les articles futurs analysé en détail** (question de David, `loader.py::select_relevant_events`) : score = `3×(recoupement variables_visibles thématique) + 1×(variables_secondaires) + 1.5×rang_portee + 0.1×min(amplitude,40)`, trié décroissant -- la rotation à mémoire (compteur d'usage) ne départage que les ex-æquo de score, ne fait jamais remonter un événement faible au-dessus d'un fort. Mode "Forcer" existant (`generate.py`, `forced_event_slug`) garantit une inclusion mais article par article, aucun réglage mensuel équivalent. **Décision actée** : pour garantir qu'un article traite d'un sujet donné, générer cet article via le mode Forcer plutôt que chercher un mécanisme d'épinglage mensuel inexistant -- donc bien choisir `variables_hint` à l'injection (poids ×3, le plus déterminant) reste le principal levier indirect. **Testé en conditions réelles par David le 3 septembre** : génération réelle (3 articles `fortress_world`, dates de rédaction distinctes et bornées au mois), écran "Mois de parution du journal", bandeau série, écran "Promouvoir un événement" de bout en bout (5 articles remontés correctement via `GET /api/edition/articles`, injection validée). Aucune incohérence de formulation temporelle relative observée sur ce petit volume -- **à continuer d'observer**, pas de correctif préventif (cohérent avec P17/Bug#27). Documentation complète : §2quinquies de `USER_MANUAL_COMPLET.md`. |
| **Suite narrative des événements + détection de basculements** | 6 septembre | Ouvert le 5 septembre (points A/B clos ce jour-là), points C/D et l'extension "détection de basculements" clos le 6 après tests réels complets. **Points C/D** : nouveau champ `developpements` (liste cumulative sur la fiche instance d'un événement -- `date_label`/`article_slug`/`resume`, `resume` = chapo déjà généré, aucun appel LLM supplémentaire), alimenté par `api.py::save_article()` après chaque forçage `sujet_central` réussi ; réécriture ciblée par substitution de texte (jamais de round-trip YAML complet, sauvegarde automatique dans `_backups/`). `forced_angle_directive` (`snapshot.py`) injecte l'historique au LLM lors d'un nouveau forçage sur le même événement. Testé en conditions réelles sur 2 forçages successifs du même événement (cas Sahel, `revolution_travail_sahel_numerique_policy_reform`) : accumulation confirmée, 2e article véritablement une suite plutôt qu'une redite. `evenements_cites`/`developpements` resserrés sur `mode == "sujet_central"` -- sans effet observable (`generate.py` force TOUJOURS ce mode depuis le 2 août), resserrement gardé par cohérence/anticipation. **Trou de plomberie résolu** : action "Promouvoir en événement" intégrée dans le panneau de détail de l'onglet Articles plutôt que dans l'ancien écran (limité au mois de parution actif) -- celui-ci entièrement retiré du GUI, route backend `/api/edition/injecter_evenement` réutilisée telle quelle. Date approximative éditable, pré-remplie avec la vraie date de l'article ; `edition_active` décoché par défaut. Filtre "Mois en cours seulement" ajouté à l'onglet Articles. **Incohérence de dates corrigée** (cas contemporain) : nouveau champ `date_precise` envoyé en plus de `date_approximative` -- consigne LLM distinguant explicitement un article contemporain de l'événement (ancrage même saison) d'un article rétrospectif (suit la période du récit). Validé en conditions réelles sur le cas contemporain (Milwaukee-Basse) ; cas rétrospectif ambigu (Sahel) accepté comme limite, pas de correctif supplémentaire. **`detect_basculements_narratifs.py` vérifié et intégré au GUI** : sélection fiable 3/3 sur vérification manuelle contre texte intégral, catégorisation (`type_bascule`) fausse 1/3 -- indication à vérifier, pas classification fiable, décision actée. Cache `state/basculements_narratifs.json` (fusion par scénario), routes `GET /api/articles/basculements` + `POST /api/articles/lancer_basculements` (timeout 600s), case + bouton + encart panneau de détail dans l'onglet Articles. Bug de chemin trouvé et corrigé : le cache s'écrivait sous le vault Obsidian au lieu de `pipeline_dir/state/`. **Hors scope initial, pas comblé** : catalogue d'entités absent de l'audit par sujet (champ texte libre seulement). **Deux ajustements UX** : fiche de détail fermée au changement de filtre/clic extérieur (`e.composedPath()` remplace `e.target.closest()`) ; bouton "Ouvrir dans Obsidian" (URI natif, aucune route backend). **Bug de fond trouvé en fin de session, corrigé** : `validate.py` interdisait aux événements custom d'être datés 2098 (borne `[2025-2097]` en dur, reliquat pré-"Mois de parution") -- borne fixe `[2025, 2098]` retenue après une piste de borne dynamique abandonnée (articles préparables à l'avance au-delà de l'édition active). Détail complet : `HANDOFF_6_SEPTEMBRE.md`. |
| **GUI Entités/Instances/Événements/Signaux** | 7 septembre | Demande de David : nouvelles sections GUI sur le gabarit Rédaction/Articles (table filtrable/triable/paginée + panneau de détail au clic) pour Entités, Instances, Événements, Signaux faibles. Scope tranché : Instances, Event_instances, Signaux faibles seulement (Entités/Événements archétypes comme sections séparées restent hors scope). Un type à la fois, de bout en bout (script d'audit → routes API → onglet GUI), validé en conditions réelles avant d'enchaîner. Structure vault confirmée : `entites/`, `instances/`, `evenements/`, `event_instances/`, `signaux_custom/` tous des dossiers plats, fichier `{slug}_{scenario}.md` pour instances/event_instances. **Instances** : `audit_inventaire_instances.py` (calque `audit_inventaire_articles.py`) résout `entite`→`entite_name` via `entites/{slug}.md` (cache mémoire), champ dérivé `transnationale` depuis `localisation.zone` vide/null -- testé sur tout le vault réel (758 instances, 0 illisibles, 0 entité introuvable, 275 transnationales, 42 clandestines ; anomalie mineure notée non corrigée, `type_dans_scenario: infrastructure|hybride` sur 1 fichier). Routes `GET /api/instances/liste` + `POST /api/instances/inventaire`, onglet GUI validé. **Event_instances** : `audit_inventaire_event_instances.py` résout `archetype`→`archetype_name` -- testé (80 event_instances, 0 illisibles ; `Custom: 80 | Canoniques: 0`, question posée à David restée sans réponse, non bloquant). **Bug de données trouvé et corrigé** : `⚠ Archétype événementiel parent introuvable` initialement à 5 -- diagnostic : 2 fichiers `evenements/*.md` réellement cassés (`incident_passage_arctique.md`, `helios_bse_active_le_protocole_ombre_les_coupures_.md`) avaient un `name:` avec un `:` non échappé, cassant tout le parsing YAML (4 des 5 orphelins venaient du même fichier, réutilisé par 4 scénarios). Scan élargi ponctuel (`scan_frontmatter_casse.py`, 1455 fichiers scannés dans les 5 dossiers du chantier) a confirmé : les SEULS 2 fichiers cassés de tout le vault. Corrigés par David via `fix_name_non_quote.py` (outil ponctuel, `.bak` + guillemets autour de `name:` uniquement). Champ `description` ajouté après coup sur demande de David. Routes `GET /api/event_instances/liste` + `POST /api/event_instances/inventaire`, onglet GUI validé. **Signaux faibles** : `audit_inventaire_signaux.py` -- pas de champ `scenario` en frontmatter, rattachement extrait d'un bloc YAML imbriqué dans le corps Markdown sous `## Trajectoire injectée` (`signal_to_state[].scenarios`), PAS `## Impact chiffré` comme d'abord supposé à tort (corrigé après lecture de 2 exemples réels -- Impact chiffré est optionnelle). **Fausse alerte trouvée et corrigée** : le script levait à tort `⚠ Entrée signal_to_state dupliquée` -- investigation (lecture de `inject_custom_signals.py` fourni par David) a confirmé qu'une entrée par variable cible est le comportement NORMAL du pipeline d'injection, pas un doublon ; corrigé pour vérifier une vraie incohérence à la place (`entrees_trajectoire` ≠ nombre de `variables_cibles`). Testé sur tout le vault réel (3 signaux, 0 illisibles, 0 incohérence, `README.md` exclu). Extension post-clôture (demande de David) : panneau enrichi avec `description` (section "Idée source") et `trajectoire` (détail complet par scénario, groupé par entrée si plusieurs variables cibles). Routes `GET /api/signaux/liste` + `POST /api/signaux/inventaire`, onglet GUI validé. **Transverse** : panneaux Articles/Instances/Événements rendus redimensionnables (glisser-déposer), classe CSS générique `.panel-resizer` + fonction JS générique `initPanelResizer(panelSelector, resizerId, storageKey)`, une clé `localStorage` par onglet (bornes 280-900px, double-clic = reset) -- panneau Signaux faibles livré directement redimensionnable. Bug trouvé et corrigé AVANT livraison (2 fois) : un edit avait supprimé l'en-tête d'un commentaire de bloc suivant dans `app.js`, repéré via `node --check` systématique avant chaque livraison. Détail complet : `HANDOFF_7_SEPTEMBRE.md`. |
| **Résumé par scénario** | 7 septembre | Demande de David : résumé de chaque scénario avec les principaux événements/acteurs. Scope tranché via choix rapides : résumé en **prose générée par IA** (1 appel LLM/scénario, pas un rapport déterministe ni un simple écran GUI table), sélection par **score d'impact** (`impact_local`+`impact_systemique_global` pour les instances, `portee` pour les event_instances qui n'ont pas de score numérique), **intégré au GUI** (bouton Générer/Régénérer). Modèle de référence : même mécanique que `detect_basculements_narratifs.py` (cache persistant, GET lit le cache seul, POST relance à la demande). Différence technique identifiée en lisant `llm_client.py` : contrairement à `detect_basculements_narratifs.py` qui utilise `call_claude_json` (JSON structuré, spécifique Claude), la prose libre appelle `call_llm(task_tier="creative_souple")` -- le tier prévu pour la "rédaction/enrichissement libre, sans contrainte d'identité tierce". `generate_resume_scenarios.py` (nouveau) réutilise directement `scanner_tout()` de `audit_inventaire_instances.py`/`audit_inventaire_event_instances.py` (pas de reparsing) -- top 15 instances par score d'impact, top 10 event_instances par portée, prompt construit depuis ces listes curatées (nom/type/rôle tronqué à 200 caractères, jamais de texte brut d'article). Cache `state/resume_scenarios.json`, mêmes conventions que basculements (`--scenario`/`--md`/`--json`, fusion non-destructive). Testé en conditions réelles par David sur `eco_communalism` : résumé jugé "très solide" -- cohérent avec le lore réel, bons acteurs/événements mentionnés, longueur cible (2-3 paragraphes) respectée. Routes `GET /api/scenarios/resume` + `POST /api/scenarios/generer_resume` (timeout 600s, calque exact de `/api/articles/lancer_basculements`). Onglet GUI "📝 Résumés par scénario" -- gabarit DIFFÉRENT (grille de cartes, pas table+panneau, une seule valeur par scénario/6 au total). Point de vigilance pour l'usage futur : contrairement aux scripts d'audit du chantier précédent (gratuits, instantanés), ce script coûte de VRAIS appels LLM -- jusqu'à 6 par régénération complète, plusieurs minutes, jamais déclenché automatiquement. Détail complet : `HANDOFF_7_SEPTEMBRE.md`. |
| **Doublons "pays entier" (`origine_reelle`) + intégration GUI** | 13-14 septembre | Ouvert le 13 sept sur un bug S11 (tracé partiel colorant un pays entier). Deux bugs structurels trouvés et corrigés le 13 dans `zone_repository.py` (`overlay_creer()` créait une entrée indiscernable d'un vrai pays_entier ; `overlay_supprimer()` recréait le doublon à chaque suppression de masque), plus `supprimer_zone_n1()` généralisée à tous niveaux. Nouvel outil `diagnostiquer_doublons_pays_entier.py` (3 itérations avant fiabilité -- v1 comparait tous niveaux sans distinguer parent/enfant, v2 signalait à tort les entités hors `zones_pays.json`, v3 ajoute `_resoudre_entite()` pour les entités composées type "Danemark / Groenland"), nouvelle méthode `retirer_doublons_pays_entier()` (distincte de `retirer_pays_des_autres_zones()`, qui casse les overlays légitimes). **Les 6 scénarios scannés** (13-14 sept) : nettoyage réel sur `fortress_world` (12 pays + Bruxelles/ANZES + Balkans occidentaux + suppression Casablanca-Périphérie), `breakdown` (Sénégal), `eco_communalism` (4 pays), `new_sustainability` (GAFAM gardé, Danemark/Groenland nettoyé), `policy_reform` (Corée du Sud + Pays-Bas) ; `reference` scanné 0 nettoyage -- **les 7 cas de conflit rencontrés au total sur les 6 scénarios se sont révélés 1 vrai bug et 6 rattachements narratifs volontaires** (ex. "Inde-Corée du Sud, nœud eurasiatique du Pacte" sous la même racine N1 que la zone conservée ; "Mourmansk" explicitement écrite comme zone de contact disputée entre deux blocs) -- leçon retenue : un nom de zone seul ne suffit jamais à juger un conflit, le texte narratif est requis. **Bug #6** trouvé sur ce dernier cas (14 sept) : `retirer_doublons_pays_entier()` n'avait aucun filtre de lignée N1, traitait une sous-zone légitime de la racine conservée comme une racine concurrente -- corrigé (`_zone_niveau1_ancestor()`, déjà présent dans le fichier, jamais branché ici), validé en dry-run réel. **Bug #5** (connu depuis le 13, root-cause visé) : la méthode écrivait `zones_pays.json` pour toute entité y compris hors `pays_liste` (clé parasite) -- corrigé (résolution contre `pays_liste` avant synchronisation, même principe que `creer_zone_n1()`), testé sur le cas "match trouvé" uniquement. Rapports de portions retirées relus et fermés sans redessin (décision de David). **Intégration GUI** (demande explicite du 13 sept) : nouveau type de chantier `doublon_pays_entier` dans le système existant `chantiers_geographie.yaml`/onglet Chantiers (pas de nouvel écran) -- proposition calculée déterministiquement à l'écriture (`--write-chantiers`, jamais de LLM), restreinte aux cas non ambigus, chaque proposition affichant un `contexte_narratif` extrait de la zone concurrente pour éviter un clic aveugle sur un cas comme ceux ci-dessus. 5 fichiers modifiés (`chantiers.py`, `app.py`, `app.js`, `index.html`, `diagnostiquer_doublons_pays_entier.py`) -- **cycle complet testé en conditions réelles** (doublon artificiel France/breakdown : écriture chantier → affichage GUI → approbation → application directe via `ZoneRepository` → vault et `zones_pays.json` corrects → rescan propre). Non testé : application en LOT (scenario/all), branche bug #5 "aucun match". Détail complet : `HANDOFF_13_SEPTEMBRE.md`, `HANDOFF_14_SEPTEMBRE.md`. |
| **Migration route S11 vers `routes_carte.py`** | 14 septembre | Dernier reliquat de la refonte Carte du 12 sept : `/api/carte/dessiner_zone_complete/proposer` était la seule route "Carte" jamais portée vers le Blueprint, laissée dans `app.py` par prudence sur un outil central plutôt que par oubli. Migrée sans changement de comportement (même sous-processus `zone_dessin_complet.py --json`, même contrat JSON -- seule la couche d'enregistrement Flask change, URL identique donc `app.js` non touché). `creer_zone_vide`, route sœur du même flux, reste volontairement dans `app.py` (non demandée). Dette de documentation corrigée au passage : le docstring de `routes_carte.py` listait encore `/api/carte/propose`/`impact` comme non portées alors qu'elles l'étaient déjà. **Testé en conditions réelles** : démarrage serveur propre, cycle S11 complet rejoué au navigateur. Détail complet : `USER_MANUAL_COMPLET.md` §7 "Refonte Carte". |
| **Doublons "pays entier" — reliquats de test** | 23 septembre | Les trois points laissés ouverts le 14 sept sont clos : branche "aucun match" du bug #5 validée (entité `Balkans occidentaux` en double artificiel sur `breakdown`, nettoyée sans aucune clé écrite dans `zones_pays.json`) ; application en LOT d'un chantier `doublon_pays_entier` validée en navigateur (doublon France/`breakdown`, bouton global filtré sur le scénario) ; échappement HTML de `cible`/`probleme`/proposition dans l'onglet Chantiers (tous types). Revue des 14 `zone_suspecte` restants faite (tri proposé, non appliqué — laissé à David). Voir `HANDOFF_23_SEPTEMBRE.md`. |
| **Overlays GeoJSON + améliorations Carte (#2)** | 23 septembre | Ouvert le 8 sept (Hyphan, zones qui coupent un pays). Reliquats clos le 23 sept : `check_overlay_portion_coherence.py` débogué en conditions réelles (3 bugs : chemin relatif au script, sortie prématurée sans overlay, doublons internes écrasés), déplacé de `generator/` vers `gui/`, intégré comme étape optionnelle `--check-overlays` de `scan_geographie_complet.py` + case GUI ; premier test réel du panneau "Zones à enrichir" (Heysham) validé, champs rendus modifiables avant application ; "overlay Allemagne enregistré sur la Norvège" constaté périmé (aucun overlay Allemagne/Norvège n'existe plus). Points résiduels déplacés en secondaire (piège couleur fantôme UK, dérive ancienne `zones_pays.json`, format d'entrée de l'affectation). Voir `HANDOFF_8/10/12/23_SEPTEMBRE.md`. |
| **Refonte architecture Carte (#2bis)** | 23 septembre | Construite et testée le 12 sept (`zone_repository.py` + `routes_carte.py`, panneau unique par zone, ~15 bugs corrigés en conditions réelles), route S11 migrée le 14. Reliquats clos le 23 sept : code mort retiré d'`app.js` (`_ouvrirPersoPanel`, `_ouvrirSplitPanel`, `_carteImpactSplit`, `_carteSplitZone`, puis `openOverlaysListePanel` sur décision de David), scan des portions orphelines relancé (3 cas, tous dans `fortress_world`, rattachés au chantier Hyphan). Portage des routes d'enrichissement LLM vers `routes_carte.py` abandonné (optionnel, fonctionnelles dans `app.py`). |
| **Scénario 1 — Hyphan : worldbuilding + injection (#1)** | 24 septembre | Ouvert le 8 sept (docx de David, apartheid corporate, Ergo-Wian). Scénario porteur : `fortress_world`. **Géographie** (8-24 sept) : Al-Hima (« Califat de Barcelone ») et Zone Interdite de Heysham créées par split du Bloc Atlantique ; Nuuk-Forteresse sous l'Espace Nordique (= « Euro-Nord », gouverné par Ergo-Wian, NAT sa filiale armée) ; Interzone renommée Zone Euro Sud (= « le Hors ») ; Interzone Corridor, Nordgard, Corridor d'Amsterdam, Zone de Koursk abandonnés ; partage France (ZES, Heysham en overlay littoral) / Allemagne (Espace Nordique) ; Finlande et Lituanie à l'Espace Nordique ; Bratislava, Genève, Tbilissi sous ZES (Almaty + Orentchev volontairement sous les Zones Grises). Sous-zones créées le 24 : `paris_hors` (N2), `evry_hors` (N3, ex-Génopole, terrain neutre de négociation), `tolosa` (N2, « Saint-Sernin-du-Désert », cité refuge de la Tribu des Cinq Nations, alliée d'Al-Hima). **Injection** (24 sept) : 16 entités `fortress_world` (Recycleurs, Cycles, Mouvement de Reconquête européenne — QG Milan, antenne Lyon —, Alpha47, Contrats de service d'Ergo-Wian, Dédoublés, Garde du Seuil, Tribu des Cinq Nations, Vikram et Anjali Raghavan, Malo, Anton Vasko, Ingrid Solberg, Aymeric de Valfort, Guilhelma, Raimon — Malo/Vasko/Raimon en réserve), guerre indo-arabe 2038 (4 event_instances), Hyphan Raghavan en instance fortress_world (orpheline de 15 ans, Dédoublée qui s'ignore) exclue des articles. Ingrid et Aymeric à Bruxelles-Forteresse. Base validée 0 erreur / 0 avertissement. Suites optionnelles : S15 du backlog actif. Voir `HANDOFF_8/10/12/24_SEPTEMBRE.md`. |
| **S11 — Outil de dessin de zone complète (entrée périmée du backlog actif)** | 12 septembre (retirée le 23) | Chantier complet et fonctionnel depuis le 12 sept (voir "Migration route S11" et "Inclusion forcée" ci-dessous) ; l'entrée périmée qui subsistait en secondaire du backlog actif a été retirée lors de la consolidation du 23 sept. |
| **Inclusion forcée d'une portion sous le seuil de bruit (S11)** | 14 septembre | Demande de David : une portion réelle et volontaire d'un pays sous `seuil_bruit` (2% par défaut, pensé pour filtrer l'imprécision de dessin à main levée) était purement jetée par `classifier_touches_pays()` (`zone_dessin_complet.py`) -- aucun moyen de l'inclure même explicitement. **Corrigé** : ces portions sont conservées sous un type dédié `ignore_bruit`, avec leur géométrie d'intersection, mais sans enrichissement Natural Earth ni rédaction LLM automatique (exclues naturellement de la boucle de génération, qui ne teste que `classification == "overlay"`). Côté panneau (`app.js`) : nouvelle section repliable "Portions sous le seuil de bruit, ignorées par défaut" sous la liste principale, case décochée par défaut, champ `portion` vide à rédiger à la main. Cochée, l'entrée rejoint directement le même circuit qu'un overlay normal (`/api/carte/overlays/creer`) -- aucun nouveau mécanisme d'écriture, indices `data-idx` préservés entre les deux sections du panneau. **Testé en conditions réelles par David, confirmé fonctionnel.** Détail complet : `USER_MANUAL_COMPLET.md` §7 "Refonte Carte". |
| **Revue des 14 chantiers `zone_suspecte` (#4)** | 25 septembre | Tri du 23 sept revu et appliqué. 11 `ignore` (choix narratifs ou faux positifs : amazonie_pacte_vert, espace_nordique_arctique, singapour_megapole, tuvalu_refugies_climatiques, al_hima — fortress_world ; bloc_eurasien_souverainiste, moyen_orient_golfe — new_sustainability ; inde_bassins_sacres, japon_archipel_resilient — eco_communalism ; espace_eurasiatique — policy_reform ; pacte_des_souverains — reference), via `chantiers.mettre_a_jour_chantier()` (script ponctuel, `.bak`). `ameriques_multipolaires` : proposition déjà appliquée par le passé (5 champs identiques), seul le statut manquait → `traite`. `bloc_persique_autonome` appliqué via « ✓ Appliquer ce chantier » (statut `stable`, relations réparées : auto-alliance et noms en clair remplacés par des slugs valides). `peninsule_iberique_cooperative` (policy_reform) : « union régionale » avec la seule Espagne → Portugal retiré de `hub_europeen_regulation` et rattaché depuis la Carte, `--apply-type-entite`, chantier `traite`. **Leçon** : une proposition `zone_suspecte` est un instantané de la zone entière au moment du scan ; l'application n'écrit que description/type/statut/tensions_internes/relations (jamais `origine_reelle`) mais écrase ces champs — relire toute proposition ancienne (la proposition Espace Nordique ajoutait Cap-Vert et retirait 9 pays). |
| **S13 — `assign_pays` : entrée `origine_reelle` incomplète** | 25 septembre | Cause corrigée dans `gui/zone_repository.py` (patch v2, `.bak`, test sur copie de `fortress_world` 6/6) : (1) entrée complète `{entite, type_entite: pays, portion: null}` en affectation et en création ; (2) **bug trouvé en lisant le code** : le ménage « retirer le pays des autres zones » supprimait aussi les entrées adossées à un tracé overlay (affecter la France effaçait l'entrée littorale de Heysham, tracé orphelin) — désormais filtré par `_paires_overlay()`, comme `retirer_doublons_pays_entier()` ; (3) zone créée depuis un clic au schéma complet (type `autre`, statut `emergent`, relations, titre dans le corps), comme `creer_zone_n1()`. `--apply-type-entite` n'est plus nécessaire après une affectation depuis la Carte. |
| **S15.1 — Ergo-Wian / NAT alignés sur Euro-Nord (fortress_world)** | 25 septembre | Retouche ciblée par script (aperçu, `.bak`, YAML relu), pas de régénération. `ergo_wian_sovereign_holdings_fortress_world` : localisation `espace_nordique_arctique` (était transnationale), rôle et responsabilités ancrés à Euro-Nord (gouvernement-entreprise, conseil des actionnaires, NAT filiale armée, main-d'œuvre importée du Hors), « PDG, ancien cadre de BlackRock » → « souverain-gérant, ancien gérant de fonds du XXIe siècle », NAT + Contrats de service en alliés. `armada_logistique_nordique_fortress_world` (NAT) : filiale armée d'Ergo-Wian, **fait connu de tous** (décision David), rôle/responsabilités/description/tensions réécrits, Ergo-Wian + Contrats en alliés ; ses 2 alliés `_reference` conservés. Contrats de service : déjà cohérents. |
| **Audit du lore — outil + première passe 6 scénarios** | 25 septembre | Nouveaux : `generator/audit_lore.py` (règles de lore, quarantaine, transnationales localisées, réciprocité, inter-scénarios ; `--llm` contradictions + relations proposées ; `--appliquer`), `documentation/lore_regles.yaml` (règles fortress_world), `generator/corriger_relations_inter_scenarios.py` ; `fix_alliances_oppositions.py` : `calculer_reciprocite()` extrait (sortie identique vérifiée) + `--ignorer-exclus`. Intégrés au GUI (2 entrées sidebar + 1 case). Corrections : `bloc_atlantique_fortress_world` (Charte de Dublin → Halifax, siège Lisbonne-Haute → Halifax-Haute, Irlande/Maroc → Groenland/Caraïbes — Irlande en quarantaine Heysham, Portugal et Maroc dans Al-Hima) ; article sciences_technologies du 21 juin (corridor Reykjavik-Édimbourg / hub Écosse-Nord → Halifax–Saint-Jean de Terre-Neuve / Labrador) ; Vikram → Hyphan retiré ; 47 relations inter-scénarios retirées (aucun équivalent dans le bon scénario) ; réciprocité propagée sur les 6 scénarios (~990 relations à sens unique, héritées surtout du lot du 24 sept) ; 2 conflits `breakdown` résolus (Arctic Passage Authority). Faux positifs v1 corrigés (négation « n'est pas neutre », Brest-Litovsk). État final : 0 erreur, 0 contradiction, 24 relations à sens unique volontaires, 2 inter-scénarios voulus (NAT). Suites en S17. |
| **S17 — Audit du lore : section « Relations & lore » en 5 étapes + écran de validation** | 26 septembre | Les 3 entrées du 25 sept (Audit du lore, 🤝, 🔀), jugées confuses par David, remplacées par une section sidebar ordonnée : 1 🔍 Vérifier le lore (gratuit ; « À faire ensuite » indique l'étape à lancer ; personnages en réserve comptés à part, « + 24 volontaires ») ; 2 🤝 Rendre les relations réciproques (`fixed_args: [--reciprocite-seule]`, Simulation et `--ignorer-exclus` cochés par défaut) ; 3 🔀 Retirer les relations vers un autre scénario ; 4 🤖 Relecture IA (`fixed_args: [--llm]`, Estimer coché par défaut) ; 5 ✅ onglet Valider les propositions (Garder/À trier/Rejeter, nom lisible et rôle de la cible, extrait cité ; contradictions avec indice « extrait présent », Marquer comme traitée, correction depuis le GUI avec aperçu, `.bak_correction` et doublement des apostrophes YAML ; Simuler obligatoire avant Écrire, réciprocité enchaînée). Nouveau mécanisme générique `fixed_args` (ajoutés par `app.py` `/api/run`). Rejet = retiré du fichier + `state/audit_lore_rejets.json` (jamais reproposé, décision David). Ancien 🤝 → « Compléter les relations avec l'IA » (section création). Premier passage `--llm` réel (Ergo-Wian, Bloc Atlantique) : ~8-10k jetons/fiche, 1 vraie contradiction sur 3, alliances au conditionnel → consignes v2 (relations certaines, `preuve` obligatoire, filtre `_HYPOTHETIQUE`, contradictions = faits incompatibles, `VERSION_PROMPT` dans l'empreinte). Règles `reference` ajoutées, messages de toutes les règles transmis à l'IA. Exceptions NAT et `--garder` supprimés (aucune relation inter-scénarios, décision David). `write_alliances_patch()` : section remplacée en place, retirée si vide. Toutes les entrées `gui_verified: true`. |
| **Lore fortress_world/reference corrigé grâce à l'audit** | 26 septembre | Halifax-Haute seul centre du Bloc Atlantique ; Bruxelles-Forteresse = vestiges du gouvernement européen, ville du Hors gouvernée par Ergo-Wian (règle `bruxelles_pas_un_centre`). Corrigés : zone `bloc_atlantique` + 6 « ni Bruxelles ni Moscou » (géographie, Orentchev), Autorité Numérique (`conseil_regulation_algorithmique`), Bloc Eurasiatique Occidental, Chambre de Recours (Bloc Atlantique, ANBA), article du 23 août. NexCore Atlantique déplacé sous le Bloc Atlantique (N2, Nouvelle-Écosse). Sentinelles (Ergo-Wian). Solberg → Sigrid Halvorsen (slug + 11 fiches). Vikram : alliance secrète hors relations. Hyphan non résistante (Vikram, Malo) ; article du 24 sept écarté (`_a_supprimer/`). Gelecek `name`. `europe_occidentale_reconstructee` → `_reconstruite` (zone, entité, instance, 22 relations, `_entities_list.json`). |
| **S15 (partiel) — texte des géographies tenu à jour** | 26 septembre | `generator/regenerer_corps_geographie.py` (sans IA, `corps_regenere()` réutilisable) reconstruit « ## Zones » depuis le frontmatter, Vue d'ensemble/Notes intactes ; même démarche que `fix_lieux_residuels.py`, aucun script ne lit ce texte. Appliqué aux 6 scénarios (jusqu'à 29 zones manquantes, origines périmées). Automatique après toute écriture de la Carte (`ZoneRepository._save_geo`, jamais bloquant), bouton GUI 📝, contrôle `validate.py` 11/11 (`--fix`). Reste de S15 (Milan/Lyon, réserve) laissé en attente. |
| **S16 — Création de sous-zone depuis la Carte** | 26 septembre | `ZoneRepository.creer_sous_zone()` (niveau = parent + 1, pas de ménage pays ni `zones_pays.json`, `origine_reelle` optionnelle), route `/api/carte/creer_sous_zone` (dry_run par défaut), bouton « ➕ sous-zone » sur chaque nœud de l'arbre. Boutons de l'arbre unifiés (`.arbre-zone-actions`), panneau latéral de la Carte redimensionnable (`initPanelResizer` + `invalidateSize`). `creer_zone_n1` n'ajoute plus de titre après « ## Notes ». |
| **S12 — Dérive `zones_pays.json`** | 26 septembre | Remesure avec la règle de la Carte (`_entite_references_pays`, nom contenu dans un nom plus long) : les écarts « aucune fiche » étaient des différences de nom (« États-Unis d'Amérique », « Danemark (Groenland) »). Restaient 3 cas : Italie (reference) réaffectée depuis la Carte à `europe_occidentale_reconstruite` ; « Arctique » (fortress_world, sans polygone) et « Internet mondial / GAFAM » (new_sustainability) retirés du json (`.bak_s12`). 0 écart sur 6 scénarios. |
| **Injection et propagation — convention d'intensité + moteur dynamique + Tracer** | 27 septembre | Question de David (comment l'influence d'un événement/signal se propage jusqu'en 2098) devenue une refonte en 8 étapes. Diagnostic : 141 doubles négations `delta_level`<0 × `polarite` −1 (`audit_polarite.py`), échelles mêlant capacité et intensité, liens de matrice incohérents, tensions calculées avant les injections. **Convention** : 0 = calme, 100 = crise pour les 12 variables, `delta_level` ≥ 0 (force), `polarite` = sens ; bloc `echelle:` par fiche variable, gouvernance et frontières inversées, santé recalée (`migrer_echelles.py`) ; `echelles.py` injecte l'échelle dans tous les prompts d'injection (+ `verifier_impact`) ; `abs(delta)` dans `snapshot.py`/`validate.py` ; matrice +1 sauf 3 amortisseurs (`polarites_matrice.py`, option b) ; sens des 153 impacts stockés réévalué par IA (`reevaluer_polarites.py`) ; `check_coherence` réécrit (crise_mutuelle / amortissement / cascade_critique), tensions après injections ; fiches scénario synchronisées (`synchroniser_scenarios.py`). **Moteur `dynamique.py`** (second ordre amorti, retards de matrice, garde petit gain `k_effectif`, sortie saturée ±15) branché dans `snapshot.py`, réglé au banc (`banc_calibration.py`) : K 0,05, gain 0,25, demi-vie 20 ans. Doublon `insurrection_rust_belt` supprimé. **Tracer** : effet net contrefactuel par scénario, récit IA vérifié (repli modèle), graphique Chart.js dans le GUI (`/api/trace/derniere`). validate 0/0/0. Suites en S19. Détail : `HANDOFF_27_SEPTEMBRE.md`. |


---

*Backlog réorganisé le 23 août 2026 : les chantiers clos entre le 21
et le 23 août (10 au total, dont un oubli du 21 août jamais déplacé)
ont été déplacés en Partie 4 et les chantiers ouverts restants
renumérotés séquentiellement. Voir `HANDOFF_23_AOUT.md` pour le point
de reprise détaillé de la prochaine session.*

---

## ✅ Signaux faibles — polarité, persistance, idées en texte libre — CLOS le 27 septembre 2026 (après-midi)

**Origine** : question de David (« fais la synthèse du mécanisme d'injection
des signaux faibles »). La lecture du code (`inject_custom_signals.py`,
`dynamique.py`, `loader.py`, `snapshot.py`, une fiche réelle) a fait
apparaître cinq défauts, puis deux demandes (persistance configurable,
outil « idées → queue »).

**Défauts trouvés et corrigés** :
1. **Double gain dans les contributeurs** (`snapshot.appliquer_dynamique`) :
   `forcage()` applique déjà `GAIN_CHOCS`, la liste « surtout : … » le
   réappliquait (force ÷4, seuil 0,2 point jamais atteint, « —
   propagation » affiché à tort). Niveaux calculés non touchés. Vérifié :
   aucun autre script ne le fait (`grep GAIN_CHOCS`). Après correctif, les
   12 variables de breakdown affichent leurs contributeurs.
2. **Une seule polarité recopiée dans les 6 scénarios** alors que la
   trajectoire narrative diverge (la fiche `decodage_langage_animaux_ia`
   n'avait des polarités différenciées que grâce à `reevaluer_polarites.py`,
   passé après coup). Corrigé : `polarite` = dictionnaire des 6 scénarios,
   `normaliser_polarites()`. Premier test réel : les 3 variables avaient
   exactement le motif de l'exemple JSON du prompt → Mistral recopiait.
   Exemple remplacé par des emplacements (`"<+1 ou -1>"`) ; second test :
   polarités différenciées d'une variable à l'autre.
3. **`delta_level: 0` dans l'exemple JSON** : un 0 recopié passait la
   validation puis était écarté en silence par le moteur. `delta_level` ≥ 1
   exigé ; plus de repli `polarite or 1`.
4. **Injection partielle remise en queue = doublons** : bloc `reprise` +
   `idee_a_remettre_en_queue` dans `needs_review.yaml`, fiche d'audit
   complétée, garde-fou section 12, `variables_cibles` = variables
   réellement injectées. Au passage : un slug déjà pris écrasait la fiche
   d'audit d'un autre signal → suffixe `_2`.
5. **Année exigée en fin de `evenement_cle`** (correctif du 13 août non
   reporté depuis les événements) : acceptée n'importe où, la dernière fait
   foi.

**Effet chiffré quasi nul en 2098** (calcul manuel : ≈ 0,2-0,4 point
résiduel pour un signal de delta 5 dont la bascule finit vers 2050-2060,
sous le seuil d'affichage de 0,5) → demande de David : rendre la durée
configurable. **Persistance** (`ephemere`/`normale`/`durable`/`permanente`)
dans `dynamique.py`, câblée pour les signaux et les événements (queue →
fiche → loader → moteur). Vérifié au préalable qu'aucun mécanisme
équivalent n'existait (seule `DEMI_VIE` globale ; `intensite` des
événements = force, pas durée ; `priorite_forcee` = présence narrative).
Pour les **instances** : persistance déduite de `trajectoire`/`annee_fin`
(« l'effet dure tant que l'entité existe »), mesurée avant/après avec le
nouvel outil `mesure_niveaux.py` : écarts ≤ 4,3 points, dans le sens de
chaque scénario ; `permanente` gardée pour les instances actives. Signal
`clerge_prompteurs_ia` passé à la main en `permanente` : il apparaît
désormais parmi les contributeurs de ses 3 variables en
new_sustainability.

**`annee_apparition`** (signaux, demande de David) : distinction apparition
(même date partout) / bascule (par scénario) ; contrainte dans le prompt +
validation. Le choc chiffré démarre toujours au début de la bascule
(option « montée dès l'apparition » proposée, non retenue).

**Idées en texte libre** : `idees_vers_queue.py` (propose, n'écrit jamais)
+ bouton GUI. Vérifié au préalable : rien d'équivalent (formulaire manuel,
modes `auto`/`auto-suggest` qui partent des manques du vault, « Promouvoir
en événement » sans LLM). Première version GUI avec une zone de texte
séparée → jugée en doublon avec Description par David → refaite : bouton
« ✨ Compléter les autres champs » sous Description. Règle d'extraction de
l'année d'apparition assouplie après le test « chine 2049 champion
économique » (champ resté vide) + rattrapage mécanique. Au passage, le
formulaire signaux ne permettait d'imposer qu'UNE variable (`select`) →
`multi_select` avec libellés.

**Tests réels** : injection `pretres_de_l_ia_2027` (3 variables, 1er essai
chacune), snapshots breakdown/new_sustainability, comparaison
`mesure_niveaux.py`, `idees_vers_queue.py` en CLI et depuis le GUI.
Testé en synthétique seulement : reprise d'injection partielle.

**Piège rappelé** : deux fois un ancien fichier resté en place
(`gui/static/app.js` non remplacé ; vérifier par `grep` d'une chaîne
propre à la nouvelle version avant de conclure à un bug).

---

## ✅ Veille signaux faibles (et correctifs de la veille état du monde) — CLOS le 28 septembre 2026

**Origine** : idée de David — un outil de veille, lancé de temps en temps,
pour repérer des signaux faibles réels (Igor Ansoff) à partir d'une liste
de sites et de livres, élargie à d'autres sources, rattachés aux 12
variables (bac `hors_variables`), notés sur 3 axes (pertinence, nouveauté,
impact), avec le choix de les injecter ou non. Définition retenue en cours
de session (David) : phénomène **déjà observable**, **marginal ou
incertain**, pouvant produire une transformation par son évolution **ou
sa combinaison** avec d'autres.

**Décisions** :
- Mode par défaut = prompt collé dans l'IA de chat de son choix (comme la
  veille état du monde ; Mistral ne fait pas de recherche web par l'API
  classique). Recherche web par API (option 1, LLM par défaut, même
  routage) et collecte locale RSS (option 2) jugées utiles, **non faites**.
- Plusieurs IA sur le même prompt, réponses fusionnées ; doublons
  fusionnés automatiquement puis validés dans l'onglet de tri (choix « a »).
- Règles de couverture (premier essai : 8 signaux sur 11 tirés par
  l'IA/le numérique).
- Tout dans le GUI : prompt collable tel quel (📋/⬇), emplacements de
  réponse par IA, onglet de tri 🔭, filtre par lot.
- Candidats sans source valable : écartés d'office à l'import
  (récupérables, réhabilités s'ils reviennent sourcés) plutôt que filtrés
  en amont.
- Livres : « dépose et oublie » (pas d'entrée YAML), lus **par API** (pas
  besoin de web), un appel par livre, rotation des pages ; repérage des
  pages par le LLM ; citation exacte vérifiée.
- Veille état du monde rangée comme les signaux
  (`veille_etat_monde_reponses/` + `archive/`, réponse
  `veille_etat_monde_reponse.md`). Fusion multi-IA de l'état du monde :
  laissée de côté.

**Défauts trouvés et corrigés** (dans l'ordre) :
1. Sous-variables utilisées comme variable par DeepSeek et Mistral →
   rattachées à la variable parente.
2. Doublon avec un signal déjà injecté (Coller-Dolittle ≈
   `decodage_langage_animaux_ia`) → contrôle 🔁.
3. `idees_vers_queue` rétrécissait le candidat → formulaire modifiable,
   description = texte du candidat par défaut.
4. Gemini : champs inventés, plusieurs `### FIN`, lignes collées → alias,
   coupe au dernier FIN, lignes « clé : valeur » inconnues ignorées.
5. Gemini : 9 URL sur 10 en 404 ; Mistral : 9/10 sans source →
   `--verifier-sources`, écart automatique, source obligatoire dans le
   prompt.
6. Emplacements GUI vides pour des fichiers autrement nommés →
   `ranger_reponses()` (renommage d'après `ia:`).
7. Deux imports dans la même minute → lot avec secondes.
8. **« Déjà connu » tronqué** : `extract_situation()` s'arrêtait au premier
   sous-titre en gras et perdait la **fin** (« mouvements de fond »,
   jusqu'à 40 % de 4 sections) — corrigé dans les 3 scripts
   (`extraire_situation_complete`, `fin_situation`). L'import état du
   monde remplace désormais toute la partie Situation.
9. Traçabilité : bloc `### SOURCES CONSULTÉES` (GEAB n'apparaissait
   jamais).
10. Livres, 1er essai : pages de bibliographie, puis de tableaux, en tête
    de la note « faits concrets » → pages de références à 0, tableaux ×0,3,
    exclusion des statistiques dans le prompt ; puis **repérage par LLM**
    (le rapport JRC : signaux dans les annexes, invisibles pour la note).
11. Livres, 2e essai : 8 signaux sur 16 **recopiés du « déjà connu »**
    (Ebola, Ceuta, Hugging Face) et attribués à de fausses pages, exemples
    inventés sur Jabbour → déjà connu retiré du prompt des livres,
    citation exacte exigée et vérifiée (page envoyée + mots présents), 1
    rejet au passage suivant.
12. Filtre `--livre` : `%20` du nom de fichier non décodé.

**Tests réels** : deux veilles web (Claude, DeepSeek, Mistral, Gemini ;
premier lot 32 candidats, second 18 écartés automatiquement / 13 à trier),
injection de bout en bout depuis l'onglet 🔭, import réel de la veille
état du monde (12 sections, diff relu : aucun mouvement de fond perdu),
rangement migré chez David, 7 documents lus par API (repérage + lecture,
≈ 20 centimes), 13 signaux livres dont ~7 retenus.

**Constats** : les catalogues (JRC) et la recherche sur les signaux
(Jabbour) donnent de bons candidats ; les synthèses (ESPAS, OCDE) donnent
des tendances connues ou des recommandations. Mistral remplit le quota
(3/3) même quand le texte est pauvre.

---

## ✅ Veille signaux faibles — recherche web par API et flux RSS (S21, options 1 et 2) — CLOS le 29 septembre 2026

**Origine** : les deux modes automatiques décidés le 28 sept et laissés en
S21 — option 1, recherche web par API (LLM par défaut, même routage) ;
option 2, collecte locale des sources (champ `rss` du YAML).

**Option 1 — recherche web par API : essayée, non retenue.**
- Aucun des trois fournisseurs ne cherche sur le web par l'appel de
  `call_llm()` : Mistral passe par l'API Conversations
  (`client.beta.conversations.start`, outil `web_search`), Claude par
  l'outil serveur `web_search`, OpenAI par l'API Responses.
- Test 1 (question courte, `mistral-large-latest`, SDK 1.10.0) : 2
  recherches, texte entrecoupé de morceaux `tool_reference` (titre + URL).
- Test 2 (vrai prompt de veille, ~5 100 mots) : **aucune recherche**
  (`connectors=Unset`), 10 signaux tirés de la mémoire, URL reconstituées
  (l'URL Nature du signal 3 en 404).
- `tool_choice` : `any` refusé (valeurs `auto`/`none`/`required`),
  `required` refusé avec un outil intégré (« Can't set 'tool_choice' to
  'required' when using built in connectors »). Seule une consigne écrite
  peut pousser la recherche.
- Test 3 (prompt régénéré, ~8 000 mots, consigne « au moins une recherche
  par signal ») : 14 recherches, 96 s, ~95 000 jetons de connecteur pour
  14 500 de prompt. 10 URL sur 12 vérifiées existantes (2 non vérifiables)
  mais **aucun `tool_reference` renvoyé** dans ce format : impossible de
  comparer aux pages lues. 2 signaux sur 10 déformés (Chili : page Böll
  sans rapport, Mar Menor mêlée ; fermes verticales IA absentes de
  l'article Afrimag), 2 gros titres (traité BBNJ, essai de Bill Gates), bloc
  « SOURCES CONSULTÉES » faux (28 sources « consultées » pour 14 recherches).
- **Décision (David)** : pas plus efficace que le prompt collé (qualité
  d'une IA de chat moyenne, coût à chaque lancement, abonnements de chat
  déjà payés). Seul gain : l'automatisation. Non codé. Recherche en deux
  temps (un appel court par variable, puis mise en forme sur les seules
  URL trouvées) gardée en réserve, ~12 fois plus chère en recherches.

**Option 2 — flux RSS : en service.**
- `verifier_flux_rss.py` : trouve le flux de chaque source (champ `rss`,
  autodécouverte `<link rel="alternate">`, adresses courantes), ne garde
  qu'un flux lisible avec des articles, écarte un flux dont le dernier
  article a plus de 180 jours (`un.org/rss.xml` et `unep.org/rss.xml`,
  abandonnés depuis 2023). `--apply` n'écrit que la ligne `rss:` (.bak).
  16 flux sur 31 sources ; les 15 autres sont surtout des institutions
  (ESPAS, PNUD, JRC, OCDE, WEF, ONU, PNUE, IFTF, Nesta, Fondation 2100,
  AIE, Knowledge4Policy, Futures4Europe).
- `veille_rss_api.py`, calqué sur les livres : articles des 30 derniers
  jours pas encore lus, résumé du flux (~1 200 caractères, pas la page
  complète), lots de 40 mélangés entre sources, `call_llm()` sans web,
  tier `structured_strict`, 0 à 3 signaux par lot. Citation exacte d'un
  article envoyé (`[A12]`) exigée et vérifiée ; la ligne source est
  réécrite en `- URL — nom` (format lu par l'import). Mémoire
  `state/rss_veille.json`, article marqué lu seulement si l'appel de son
  lot a réussi. Réponse `veille_signaux_reponse_rss.md` (`ia: rss`).
- **Prompt collé recentré** (décision David) : les sources à flux ne sont
  plus données comme sources de départ, elles sont signalées comme déjà
  lues ; l'IA se concentre sur les 15 autres et sur l'élargissement.
  Redondance jugée faible (l'IA lisait peu ces sources ; les doublons sont
  fusionnés à l'import).
- `import_signaux_faibles.py` : `rss` dispensé du bloc « SOURCES
  CONSULTÉES », comme `livres`.
- GUI : entrée « 📰 Signaux faibles — Lire les flux RSS (API) » et
  emplacement « Réponse des flux RSS » dans l'import (`gui_verified: true`).

**Tests réels** : 211 articles (15 sources avec texte ; Hacker News : 30
titres sans texte, ignorés) → 6 lots → 12 signaux, tous passés au contrôle
des citations → import : 12 URL sur 12 OK, 2 fusionnés dans des candidats
du 28 sept encore à trier (hébergeur « terroriste », centres de données et
eau), 10 nouveaux candidats. Deuxième passage : 0 article à lire.

**Constats** : bons candidats (incidents d'agents IA, nature dans les
instances d'entreprise, surveillance citoyenne de la radioactivité à La
Hague, Hope Theatre thaïlandais, chiens de dépistage augmentés à l'IA) ;
plus faibles : mesure grand public (Wegovy), tribune (BCE). Mistral reprend
des titres de la liste « déjà repérés » malgré la consigne et utilise des
sous-variables comme identifiants (rattachées à l'import).

---

## ✅ S23 — Génération d'articles : signatures, lieu ≠ zone, journaux manquants, rezonage, temporel — CLOS le 4 octobre 2026

**Origine** : défauts rendus visibles par le site des revues (3 oct).

**Signatures (83 articles)** : `audit_signatures.py` — toutes antérieures
aux correctifs du 23-25 août (remontée N1, `metadata["journaliste"]`) ;
pas de bug actif sauf un article sans zone qui sautait le chemin 1 sans
avertissement (WARN ajouté dans `get_journal_profile()`). Coquille
`_reconstructee` : renommage du 26 sept non reporté dans `journaux.yaml`.

**Lieu ≠ zone (bug actif)** : avec une zone fixée dans `generate.py`, les
6 entités du prompt étaient tirées par thématique dans le monde entier
(cas réel : journal Maghreb consacré à Kharg). Correctif : jusqu'à 3 places
réservées aux instances de la zone du journal (N1 + sous-zones,
`loader.zones_du_journal()`), au plus 2 instances d'autres N1,
transnationales libres ; `build_snapshot(..., zone_article=None)`. Séries
et manuel non concernés (pas de zone fixée). Testé en réel : article
Maghreb ancré à Oujda/Tlemcen.

**Journaux** : 9 zones N1 de septembre sans rédaction → 18 rédactions
créées (`--update` ; 7 lots échoués nettoyés puis relancés). Rédaction de
sous-zone prioritaire (`_resoudre_zone_redaction()`, Nuuk). `validate.py`
section 12 `[JOURNAUX]` (clé orpheline, rédaction factice, zone N1 sans
rédaction).

**Articles hérités** : la `zone_principale` d'avant le 21 août avait été
reconstituée après coup → `rezoner_articles.py` (LLM, pays et sous-zones
fournis, `hors_zones` possible, cache, `--corriger`) : 68 articles rezonés,
6 corrections manuelles (Bruxelles, Tbilissi → Zone Euro Sud ; Kharg →
Proche-Orient). Hanse Baltique rattachée à l'Arc eurasien (breakdown).
Puis `reattribuer_signatures.py` : 94 signatures curatées. 8 articles sans
`ligne_editoriale` → `pro_pouvoir` (journaux cités). `export_revues.py` :
orateurs et double slug. Site : 219/219 publiables, tous signés.

**Temporel** : `audit_temporel.py`, 12 passages, 3 vraies erreurs corrigées
(« d'ici 2050/2070 » → 2115/2120), règle ajoutée au prompt système.

Leçon : l'archive du backlog (rétro-application P20, bug #26, correctif du
25 août) expliquait la moitié du diagnostic — la consulter avant de
corriger des données héritées.

---

## ✅ Site des revues — titres, recherche, continents, Hyphan (chantier 5, partiel) — CLOS le 5 octobre 2026

Points du chantier 5 (toujours ouvert pour les identités visuelles, les
photos, l'audio et le multilingue) traités et publiés le 5 octobre :

- **Guillemet orphelin** : `nettoyer_corps()` retirait tout guillemet en tête
  ou en fin de titre (`.strip("«»\"“” ")`), même s'il n'encadrait qu'une
  citation. 24 titres touchés (pas seulement « isruter ») ; corrigé par
  `retirer_guillemets_englobants()` (guillemets retirés seulement s'ils
  encadrent le titre entier). Vérifié par comparaison ancien/nouveau `<h1>`
  sur le site.
- **Titres en capitales** : 14 articles, 9 thématiques. Correction à l'export
  (`normaliser_capitales()`, vault intact) : casse reprise du corps, du chapô
  et de l'`image_prompt` ; v2 pour les noms propres vus seulement en début de
  phrase (Occitanie) avec `MOTS_OUTILS` contre « Quand Les… » ; « Occitanie »
  restait en minuscules car absent du corps (présent dans le frontmatter) →
  appel élargi au chapô et à l'`image_prompt`. Consigne ajoutée au prompt.
- **Recherche** : loupe par revue + recherche globale sur le kiosque, texte
  complet, sans serveur (`patch_recherche_revues.py`). Testée sur mini-vault
  (build + JS sous node) puis publiée.
- **Continents** : un article sur le Sahel apparaissait sous « Amériques »
  (Bloc Souverainiste Non-Signataire, 20 pays américains, 6 africains, 1
  asiatique). Revue des blocs mixtes (≥ 15 % hors du continent affiché) :
  5 forçages dans `continents_zones.yaml` (3 → Monde, al_hima → Europe,
  arc_sahelo_mediterraneen → Afrique).
- **Fausses alertes vérifiées** : « Lyon-Métropole avec un journal
  indo-pacifique » = siège de la revue (Séoul) affiché sur la page, géographie
  correcte ; « Arc eurasien / Afrique » et « Réseau Vivant Continental » =
  articles correctement rattachés (sujets mondiaux).
- **Audit des revues** ajouté au GUI (Validation, `gui_verified: true`),
  option `--mois` retirée (sans effet en mode audit).
- **Bloc de métadonnées resté dans le texte** : 1 article réparé
  (`reparer_bloc_metadonnees.py`), chapô de revue régénéré.
- **Hyphan** : exclue des articles hors `reference` (5 instances), 4 articles
  du lot forcé du 24 sept retirés dans `_a_supprimer/`. Diagnostic : instances
  dans les 6 scénarios, seule fortress_world était exclue ; les 5 articles
  venaient d'un même lot « Forcer, tous les scénarios ».

Leçon : chercher un défaut signalé par David directement dans le site
construit (`site/`, `recherche.json`) avant de soupçonner le vault — trois
« incohérences » sur quatre étaient des effets d'affichage.

---

## ✅ S26 — Journal couvrant un fait d'une autre zone — CLOS le 6 octobre 2026

**Origine** : demande de David (5 oct) — en mode Forcer, c'était toujours le
journal de la zone de l'élément qui écrivait ; aucun moyen de traiter un fait
étranger comme sujet principal, vu depuis une autre zone (« page
International »).

**Conception** (validée par David) : `zone_principale` = zone du journal
(rangement sur le site) ; la zone de l'élément devient `zone_evenement`.
Approche minimale : en mode Forcer, `generate.py` met la zone du journal dans
`config["zone_slug"]` — le journal, la signature, l'ancrage local des
instances et `zone_principale` suivent sans toucher `api.py`.

**Fait** :
- `patch_s26_journal_etranger.py` : `generate.py` (`--forcer-zone-journal`,
  scénarios limités à ceux où la zone a une rédaction pour la ligne,
  `zone_evenement`) ; `prompt_builder.py` (consigne « Couverture d'un fait
  étranger » à la place de « ancré dans la zone » si les deux zones
  diffèrent ; zone de l'élément détaillée dans la géographie). `.bak_s26`.
- Champ GUI d'abord en texte, puis **liste déroulante** à la demande de David
  (`patch_s26_liste_zones_journal.py` : `app.py`, type
  `zones_journal_forcer` ; `scripts_config.json`, `slug_select` rechargé sur
  élément / type / ligne). `.bak_s26_liste`.

**Tests** : dry-run (journal maghrébin, consigne présente, ancrage absent,
deux zones détaillées) ; génération réelle Kharg-9 / policy_reform /
maghreb_atlantique — signature et `zone_principale` corrects, regard local et
sources à distance ; article retiré ensuite (troisième « casino des données »,
doublon avec le site). Liste GUI confirmée par David.

**Limite** : l'IA reprend largement la description de l'instance (titres
recyclés) — même cause que S25.

---

## ✅ S25 (partiel) — Kharg-9 : cooldown durci, exclusion, doublon — 6 octobre 2026

Mesure : présence encore forte après les correctifs d'août (eco 5/8,
policy 5/17, fortress 11/38 depuis le 22 août), 24 cas sur 27 via la
sélection d'instances. Cause : le cooldown 3/2 laissait ≈ 60 % de présence à
une instance très bien notée. Fait : cooldown 2/3 pour toutes les instances
(`loader.py`, `.bak_s25`, ≈ 40 % au plus) ; Kharg-9 exclu en eco_communalism ;
doublon *Le Nexus qui défie Genève* retiré (site : 167 articles) ; paire
« Dernier Souffle » vérifiée, gardée. Piste « baisser l'impact » écartée.
Reste en surveillance dans le backlog actif (mesurer l'effet sur les
prochaines séries).

---

## ✅ Petits chantiers clos le 6 octobre 2026

- **`nouveau_califat_barcelone`** (new_sustainability) : zone N1 vide (ni pays
  ni description, statut « dominant »), probablement créée par
  `creer_zone_vide`. Supprimée depuis la Carte ; ses 2 rédactions retirées de
  `journaux.yaml` (*Al-Mithaq Al-Barceloni*, *Al-Balagh al-Muqawim*, 6
  journalistes chacune, `.bak_califat`). validate 0/0/0.
- **« Rédaction à <ville> »** sur le site (pied de page, bandeau de la Une,
  kiosque) : `patch_redaction_siege.py`, `.bak_redaction`. Site republié.
- **Nettoyage** : `publier_site.sh` exécutable ; `nettoyer_placeholders_
  journaux.py` supprimé (doublon, aucun appel) ; `_a_supprimer/` supprimé ;
  `reparer_bloc_metadonnees.py` relancé en aperçu (0 article).
- **Hacker News** retiré des flux RSS (`rss: null`, `.bak_hn`).
- **Clos par décision (non retenus / acceptés)** : S3 (renommage des YAML
  génériques), S6 (tier `strict` sur Claude Sonnet 5), S7 (métaphores vs.
  descripteurs pour `ton_personnel`), S10 (`_index.md` non cumulatif),
  `_extract_byline()` (repli seulement depuis le 25 août).

Leçon : une zone ou un journal créé « vide » passe tous les contrôles
(`validate.py` ne demande ni pays ni description) — c'est le site (continent
deviné) qui l'a révélé.

---

## ✅ S22 — Injection des signaux : exception, `+1`, fence, événements frères — CLOS le 9 octobre 2026

**Test réel** : idée « protocoles P2P chiffrés par radio maillée »
(`reseau_maille_radio_chiffre`), devenue le signal
`reseau_mobile_decentralise_urgence`, 3 variables cibles.
- **Exception pendant l'écriture** (correctif du 5 oct) : déclenchée pour de
  vrai sur `geopolitique_conflits` (bloc YAML non refermé). Écriture annulée,
  fiche et registre restaurés (`git diff` vide), les deux autres variables
  injectées, entrée de reprise produite. ✅
- **`"<1 ou -1>"`** : aucune relance, Mistral ne recopie pas l'exemple. ✅
- **Fence manquante** : l'historique git la fait disparaître entre le 27 juin
  et le 2 août → ancien bug d'`undo_custom.py` (corrigé le 27 juillet), même
  origine probable que `organisation_territoires.md`. Réparée en fin de
  fichier (`.bak_fence`). Point « origine inconnue » clos.
- **Événements recopiés entre variables d'un même signal** : en reprise, la
  variable restante échouait 3 fois sur 3 (contrôle anti-doublon du registre,
  essais 1 et 3 identiques). Vérifié d'abord que ce n'était pas une
  restauration incomplète (aucune ligne `geopolitique_conflits` au registre).
  Cause : en reprise, `sibling_events` ne contenait pas les événements des
  variables déjà injectées au premier run, et la relance ne nommait pas les
  événements refusés. Correctif `patch_s22_evenements_freres.py`
  (`inject_custom_signals.py`, `.bak_s22_freres`) : événements frères relus
  dans le registre, liste « ⛔ ÉVÉNEMENTS DÉJÀ REFUSÉS » cumulée entre
  relances. Reprise passée du premier coup ; 18 lignes au registre, validate
  0/0/0. Queue rechargée par script (`.bak_reprise`, `.bak_reprise2`).

---

## ✅ Mistral Large 4 — évalué, non retenu par défaut — 9 octobre 2026

- **Disponibilité** : `mistral-large-4` (aperçu public, sorti le 6 oct) ;
  `mistral-large-latest` reste Large 3 (`mistral-large-2512`).
- **Bug à l'appel** : modèle qui raisonne, `message.content` = liste
  [réflexion, texte] → « Article généré : 2 caractères » puis `TypeError`.
  Correctif `patch_llm_large4.py` (`llm_client.py`, `.bak_large4`) :
  `_texte_reponse()` ne garde que les morceaux texte, journalise ce qui est
  écarté ; une chaîne simple passe inchangée. Ajouté au sélecteur
  (`gui/config.json`, `.bak_large4`).
- **Test** : même article (eco_communalism, opposition, société, Sri Lanka),
  Large 3 puis Large 4. Large 4 : premier appel entièrement consommé par la
  réflexion (4 000 jetons, 0 caractère), sauvé par le retry de longueur ;
  écriture plus propre, précision locale remarquable, longueur respectée,
  mais beaucoup moins d'éléments du vault. Large 3 : mieux relié au monde
  d'Ourrassol, mais trop long pour une brève.
- **Coût** : tarifs 1,36 / 4,18 $ par million (Large 3 : 0,50 / 1,50), mais
  c'est la réflexion qui pèse : **×4 à ×7** par article.
- **Décision (David)** : Large 3 reste par défaut, aucun tier changé, Large 4
  disponible pour des essais (« Forcer ce modèle »). Suite : S29.

---

## ✅ S27 (étapes 1-2) — Simulateur « et si ? » v1 → v6 — 9 octobre 2026

Livré dans la journée, testé sur deux hypothèses dans les 6 scénarios.
- **v1** : niveaux (étage A), puis aperçu de carte (étage C), puis lecture IA
  (étage B, `--consequences-ia`). Tensions comparées par paire (source,
  cible) pour éviter le bruit « apparue + disparue » ; zone quittée limitée
  aux N1 ; fichier de géographie absent = erreur explicite.
- **v2** : slugs de zone pris pour des entités, contresens sur l'axe des
  trajectoires, effets lointains au détriment des acteurs locaux, types de
  zone inventés → règles dans le prompt, entités « DIRECTEMENT CONCERNÉE »,
  2 effets lointains au plus, type invalide remplacé par « autre ».
- **v3** : recul sur la phase de montée rejeté.
- **v4** : le cache gardait le résultat déjà filtré (règles nouvelles non
  appliquées) → il garde la réponse brute et la revérifie à chaque lecture ;
  accents normalisés ; rattachement à une zone qui contient déjà le pays
  rejeté ; instances listées limitées à celles du pays. Numéro de version
  affiché dans le rapport (une copie non mise à jour avait faussé un run).
- **v5** : une seule destination de carte par pays ; recul dans la phase de
  déclin rejeté (renaissance vers ascendant permise).
- **v6** : champ `contraintes:` (faits imposés) — la description seule
  n'avait pas suffi à corriger le « tritium extrait de gisements » ;
  règle de contiguïté géographique dans le prompt (respectée en partie).

**Ce que les tests ont montré** : lectures nettement différentes d'un monde à
l'autre, acteurs locaux au centre, contrôle fiable ; limites : pays déplacé
en entier seulement, ampleur chiffrée faible (S19), variation d'un tirage à
l'autre, rattachements géographiquement absurdes encore possibles. Suites
dans le backlog actif (S27).

---

## ✅ S27 (étapes 3-5) — Simulateur « et si ? » v7 → v7.9.1 — 10 octobre 2026

Partition, région, mode rupture et entrée GUI, chaque version tirée d'un
rapport réel.
- **v7 — partition** : un pays coupé en parties, chacune dans une zone
  existante ou nouvelle, avec sa `portion` ; modèle France par défaut
  (`zones_pays.json` → `null`), modèle Allemagne avec `partie_principale`.
  Imposée dans le YAML (prioritaire) ou proposée par la lecture IA, contrôlée,
  jamais écrite. Testée : Brésil en 3 parties (invasion, fortress_world).
- **v7.1** : partition des États-Unis entre un bloc et sa propre sous-zone
  → deux parties sous la même zone N1 refusées (contestation interne, pas un
  changement de mains).
- **São Paulo** (`fortress_world`, S14) : rattaché au Brésil par David depuis
  la Carte (portion + tracé).
- **v7.2** : « Inde » trouvé dans « indépendants » → mentions en mot entier
  (`zone_repository.py`, `_mot_present()`) ; modèle JSON ambigu (parties avec
  `zone` et `nouvelle_zone`) corrigé.
- **v7.3** : l'exemple « Nordeste et Amazonie » de la consigne amorçait des
  partitions du Brésil dans les 6 scénarios, même pour un choc politique →
  exemple neutre, règle « carte seulement si un territoire change de mains »,
  champ `carte: non` (filtre mécanique).
- **v7.4 — mode rupture** : peste à 25 % de mortalité = +1 à +3 points en
  mode choc (GAIN_CHOCS, demi-vie, plafond autour de la référence). Le mode
  rupture déplace la référence elle-même (`dynamique.simuler(ruptures=…)`,
  non-régression vérifiée au chiffre près) : démographie +25 à +28 là où il y
  a de la marge, tensions 2 → 13-16 dans les mondes qui allaient bien.
  Décision de David : mode réglé pour toute l'hypothèse.
- **v7.5** : en rupture, l'IA faisait « disparaître » 7 zones → avec
  `carte: non`, statut `disparu` écarté (option A de David). Validé depuis le
  cache, sans appel payant.
- **v7.6 — région** : sous-zone sans changement de mains, contrôlée par
  `creer_sous_zone(dry_run=True)`. Testée sur le Nordeste (fortress_world).
- **v7.7 — entrée GUI**, puis **v7.8** à la demande de David : liste
  déroulante des hypothèses (plutôt qu'un id à taper) et onglet « Nouvelle
  hypothèse » (assistant `hypothese_depuis_texte.py`, voie B choisie par
  David : bloc YAML proposé, modifiable, vérifié, puis ajouté — plutôt qu'un
  formulaire champ par champ). Consigne de fidélité resserrée après une
  première proposition qui inventait dates et secteurs, repris en
  contraintes. **v7.8.1** : garde-fous contre le double ajout (panneau vidé,
  « Ajouter » verrouillé, refus d'un même nom ou d'une même description),
  après un constat de David.
- **v7.9 / v7.9.1 — bruit des relations** : diagnostic sur le cache —
  l'IA inventait l'action « renforcée », omettait parfois l'action, oubliait
  le suffixe de scénario, prenait des zones pour des entités. Corrections
  automatiques listées (seulement pour les relations gardées), messages
  clairs, entités « transnationales » acceptées. Écartées 56 → 45 sur
  `ia_majorite_travail_2040`, 6 relations récupérées.
Hors S27 : résidu `needs_review` des signaux (cas S22 déjà traité le 9 oct)
vidé. Récit IA du simulateur gardé tel quel ; idée de synthèse haut niveau
notée (S27).

---

## ✅ S27 (phase 3) — Liste d'application v8 → v8.14 — 10 octobre 2026 (après-midi et soir)

*Clos comme chantier de code ; la phase 3 reste **en service, non validée**
(aucune liste appliquée pour de vrai, voir S27 dans `BACKLOG_ACTIF.md`).*

Cadrage avec David avant le code : liste dans le rapport, lecture seule, sans
appel IA, une par scénario. Première liste d'impacts trop courte, complétée
après relecture des manuels et du backlog (localisation des fiches, relations
entre zones, continents du site, couverture des journalistes, orateurs, rupture
réelle via la référence, `trace_injection` et banc, marqueurs perdus à la
régénération, `lore_regles.yaml`, articles non publiables, chapôs et résumé).
Lecture de `simuler_et_si.py` puis de `loader.py` : `load_instance` garde déjà
`exclure_articles`, `priorite_forcee`, `injection.type`, `localisation`,
`annee_fin`.
- **v8** (`patch_s27_v8.py`) : `liste_application()`, trois scans (fiches
  localisées, articles, rédactions avec `type_diffusion`), rendu à cocher,
  entrée d'injection commune. Testé sur faux vault (partition, zone vidée,
  rédaction orale, rupture, scénario vide).
- **v8.1** (`patch_s27_v81.py`), après le premier rapport réel
  (invasion_bresil_2029, fortress_world) : portion et tracé actuels du pays à
  retirer (São Paulo) et zone passant de pays entier à portion (Amazonie) ;
  proposition de carte IA écartée → plus d'étape ; articles des zones qui
  reçoivent un morceau retirés (12 → 5) ; titre lu dans le texte ; étape Lore
  réservée aux zones mortes et faits imposés ; note « tirage IA » ;
  avertissement si `--scenario` limite l'injection commune.
- **v8.2** (`patch_s27_v82.py`) : zone qui perd un pays sans disparaître → seuls
  les articles qui citent ce pays (Venezuela quittant `zones_grises_tampons` :
  articles eurasiatiques écartés, 5 → 1). L'article restant (« Bruxelles-
  Forteresse, 12 octobre 2098 ») cite deux entités dont la trajectoire change :
  légitime.
Constat : l'injection réelle (`inject_custom_events.py`) recalcule les forces
par IA ; les forces simulées ne sont pas transmises (étape de comparaison).

**Soir (v8.3 → v8.14)**, à partir de la question de David : « avec ce rapport,
suis-je capable d'évaluer toutes les modifications à apporter au lore ? »
(réponse : pas encore — rien sur les fiches qui citent le pays sans y être
localisées). Puis test des six scénarios à chaque version, puis d'autres
hypothèses pour vérifier que les correctifs ne valent pas que pour le Brésil.
- **v8.3** : section « Fiches à relire » (termes : pays dont la carte change,
  leurs grandes villes de `villes_principales.json` via `pays_mapping.json`,
  pays et noms propres de l'hypothèse ; mot entier, sans casse ni accents ;
  registre seulement après la date ; 25 fiches par type au plus). « Pression »
  en tête de phrase n'est plus un nom propre.
- **v8.4** : sous-zones citant une ville du pays (à déplacer ?), sous-zone à
  plusieurs pays jamais rattachée en bloc, jamais vers elle-même, alertes de
  carte devenues étapes (zone N2), bruit de localisation réduit, libellé du
  registre.
- **v8.5** : villes non comptées comme autres pays ; sous-zones de ville
  rangées sous un autre N1.
- **v8.6** : « États-Unis » = « États-Unis d'Amérique » ; ailleurs, sous-zone
  signalée seulement par son nom ou ses territoires (plus Séoul ni Nairobi) ;
  zone N1 au nom d'une ville du pays (Salvador) : reste à part ou rejoint ?
- **v8.7** : ville homonyme d'un pays (Salvador / El Salvador) ignorée dans
  les territoires.
- **v8.8** (fusion) : « États » de « pétro-États » (249 fiches) écarté, mots
  génériques complétés ; termes en double fusionnés ; Haïfa (territoires en
  Israël) n'est plus « à déplacer avec Iran ».
- **v8.9** (extrême droite, sans carte ni nom propre) : relecture IA proposée
  (`audit_lore.py --llm --estimer --limit 10`, `--limit 10`, `--zone`).
- **`--refaire`** des trois hypothèses (18 appels) : partitions et régions en
  nombre, d'où :
  - **v8.10** : contrôle de la lecture IA — nouvelle entité dans une zone créée
    par la même lecture gardée (6 cas) ; partition — retirer le pays d'une zone
    quittée qui le porte entier (5 scénarios), sous-zone cible d'une partie
    plus « à répartir » ;
  - **v8.11** : région sans déplacement de sous-zones (Khorasan) ; « Golfe »
    cherché comme « Golfe persique » (34 → 17 fiches, plus de golfe de
    Finlande).
- **v8.12** : sauts émergent/marginal → dominant/mature signalés « ⚠ »
  (choix b de David : garder et signaler).
- **v8.13** (peste, rupture) : l'événement est aussi créé pour le récit
  (sinon ni registre ni articles ne connaissent la pandémie), bloc
  `impact_sur_variables` à vider ; référence au plafond (≥ 99,5) signalée ;
  banc de calibration.
- **v8.14** : nom français de ≈ 110 villes (« Moscou » : 22 fiches trouvées
  sur la fusion) ; nom court des sous-zones du pays (« Corridor
  Oural-Caspien », « Sertão »).
- **Récit** (`trace_injection.py`) : `[:200]` coupait la liste des variables
  au milieu d'un mot → énumération « … et N autres » (`patch_s27_recit.py`) ;
  noms des variables accentués mot par mot, faute de nom lisible dans
  `variables/` (`patch_s27_recit2.py`).

---

## ✅ S27 (pipeline d'injection) — Impositions, v8.15, passe exhaustive v1 → v9.5, banc de rejeu — 11 octobre 2026

*Clos comme chantier de code ; la suite (branchement de la passe dans le
simulateur, étape « décider », correction du ⚠ des variables) est dans S27 de
`BACKLOG_ACTIF.md`.*

Demande de David : un outil d'injection unifié où l'évaluation précède
l'injection (« 1. je teste l'injection d'un événement, 2. je décide si
j'injecte »), le simulateur servant d'évaluation. Deux options exposées :
(a) injecter l'événement fidèle à la simulation, (b) appliquer aussi les
conséquences cochées ; retenu : (a) d'abord, étape vers (b).
- **Impositions** (`patch_s27_injection_imposee.py`, `inject_custom_events.py`,
  `.bak_imposee`, 1880 → 2046 lignes) : `lire_impositions()` (contrôle, aucune
  correction silencieuse), `appliquer_impositions()` (impacts, date,
  `date_label`, propagation ; ⚠ si `impossible_dans_scenario`), appelé après
  chaque `truncate_actors` ; bloc « VALEURS IMPOSÉES » dans le prompt de
  l'étape 2 ; scénarios déduits des clés d'`impacts_imposes` si `scenarios`
  est vide ; `variables_hint` = variables imposées ; `edition_active` ignoré si
  `date_imposee` ; `QUEUE_TEMPLATE` documenté. Dry-run réel : `[imposé]`, date
  2029, forces conformes ; ⚠ trompeur « 8 variables reçues au lieu de 4 max »
  (troncature avant la reprise imposée) — correction notée, non faite.
- **Simulateur v8.15** (`patch_s27_v815.py`, `.bak_v815`, 2552 → 2579 lignes) :
  `_rendre_injection_commune` ajoute `date_imposee`, `impacts_imposes` (tous les
  scénarios de l'hypothèse) et `via_matrice_impose` ; ⚠ simulation limitée,
  ⚠ force > 25 ; rupture : date seule ; étape « Élément » = vérifier.
- **Acteurs** : la simulation en proposait 9, le plafond d'injection est 4 ;
  David : « je veux être sûr que l'impact d'un événement sur tout le lore est
  considéré » → **passe exhaustive** (accord de principe : entités les plus
  touchées en `acteurs_hint`, 4 au plus).
- **`et_si_exhaustif.py`**, versions testées en réel chez David :
  - v1 (invasion / fortress_world) : bruit massif ; v2 : lien direct nommé,
    conditionnel écarté, règles de trajectoire, texte seulement si la phrase
    devient fausse, extrait mot pour mot ; v3 : sortie coupée à 4000 jetons →
    8000 + redécoupage en deux (marqueur `decoupe` en cache), seuil variable
    2 points, texte qui élargit écarté, « … » retirés avant vérification ;
  - fusion / policy_reform : événements sans réponse → v4 rattrapage ; textes
    qui atténuent écartés sauf « faux » ; v5 : liste des fiches en fin de prompt,
    réponses hors du lot comptées à part (59 → 191 écartées n'était que ça) ;
  - peste / breakdown : 74 trajectoires sur 150 instances (lien variable
    passe-partout, territoires inventés). David : « j'ai peur qu'à chaque
    nouvelle hypothèse il y ait de nouvelles modifications et que l'outil ne
    soit pas exhaustif » → **v6 : classer au lieu de filtrer** (obligatoire /
    possible, critère unique, contrôles qui rétrogradent) : 45 fiches à
    corriger ; v7 : disparition seule obligatoire + contre-lecture → 8 ;
    v7.1 (exemples neutres, argumentaire masqué) → 1 ;
  - invasion v7.1 : 2 obligatoires (Pacte Vert ↔ Pacte des Forteresses) ; David
    ne voit pas d'obligatoire manquant ;
  - v8 : tri mécanique des possibles (score) — disparitions refusées en tête ;
    v9 : regroupement par fiche, 20 prioritaires choisis par l'IA ; v9.1 :
    propositions sur fait inventé exclues de la priorité ; v9.2 : « douteux »
    aussi sur les possibles (Lagos, Sertão sortis) ; arrêt des réglages du
    classement.
- **Itérer plus vite** : David sur iMac mi-2011 (High Sierra), pas de session
  liée → **export + rejeu** : `export_et_si.py`, banc `rejouer.py` /
  `evaluer.py`, `reference.json`. v9.3 (conditionnel non signalé), rejeu
  identique au rapport v9.2 de David.
- **Cas ajoutés** : extrême droite / new_sustainability, IA 60 % /
  eco_communalism, fusion relancée, **`destruction_geneve_2076`** (cas à
  réponse connue). Premier passage commande collée (« /dev/nullpython3 ») →
  commandes en une ligne.
- **v9.4** : Genève à 0 obligatoire → règle territoire hors carte (lieu nommé
  par l'hypothèse) ; verdicts de contre-lecture en cache un par un ; temps :
  le passé ne change pas, choc amorti, ligne « effet résiduel » (extrême
  droite : 20 faux obligatoires, Israël / Iran pour un conflit de 2026-2027).
  Score 26/33 puis 29/33 ; Israël / Iran réglés, l'IA écrit « impossible même
  après amortissement » pour l'extrême droite.
- **Réponses de David** (référence) : extrême droite → compatibles ; invasion →
  rupture obligatoire ; RPDA → pas obligatoire ; Résidu de Genève → obligatoire.
  Critère qui en sort : acte matériel (invasion, destruction) contre tendance
  diffuse.
- **v9.5** : champ « fait » (matériel / tendance), décision par le code ; lieu
  ou date de la fiche dans la contre-lecture. **26/27 verdicts**, priorités
  4/6. Banc emballé dans `generator/rejeu/` (`LISEZMOI.md`).

---

## ✅ S27 (pipeline d'injection, suite) — Passe branchée v8.16 → v8.16.2, étape « décider » v8.17 → v8.17.1, GUI — 12 octobre 2026

*Clos comme chantier de code ; la suite (application réelle d'une liste,
décision S19, amplitude des chocs, phase 4) est dans S27 de
`BACKLOG_ACTIF.md`.*

Points 1 à 3 de S27 dans l'ordre proposé le 11 oct, plus deux demandes GUI.
- **Point 1 — passe dans le simulateur** (`patch_s27_v816.py`, `.bak_v816`,
  23 remplacements) : `--passe-exhaustive` ; obligatoires dans la liste
  (trajectoires, relations, textes en « Fiches à relire »), marqués
  « [passe exhaustive] » ; section « Possibles (facultatif) » (20
  prioritaires, puis « … et N autre(s) ») ; relations rompues d'une entité
  disparue regroupées par entité ; passe rendue dans le rapport après la
  lecture IA ; lecture IA prise en cache si elle n'a pas été demandée.
  Premier test Genève : 75 → 59 étapes.
- **v8.16.1** (`patch_s27_v8161.py`) : la recherche par mots ne cite plus les
  instances et événements déjà relus par la passe (34 étapes « cite Genève »
  en double).
- **Constat** : la passe dépend de la lecture IA (contexte « déjà retenu ») ;
  une nouvelle lecture l'a relancée (≈ 0,10 $) : 24 → 14 obligatoires et
  incohérence (Archives Neutres « résiduel » d'après la lecture, alliances
  rompues « parce qu'elles ont disparu » d'après la passe). Banc : toujours
  26/27. Choix : signaler, pas de règle IA.
- **v8.16.2 et point 2** (`patch_s27_v8162.py`, deux fichiers, tout ou rien) :
  ⚠ mécanique sur une relation rompue qui invoque une disparition non
  déclarée ; `acteurs_hint` (poids : trajectoire lecture 2, trajectoire passe
  3, texte 2, extrémité de relation 1 ; 4 par scénario ;
  `acteurs_hint_count` = maximum par scénario). `inject_custom_events.py` :
  plus de troncature ni de ⚠ « N variables » quand les impacts sont imposés ;
  `actors_hint_sc` filtre les slugs suffixés d'un autre scénario ;
  `QUEUE_TEMPLATE` documenté.
- **Option A — case GUI** (`patch_s27_gui_passe.py`, `.bak_gui_passe`) :
  « Passe exhaustive : relire toutes les fiches (payant) » après la lecture
  IA. Vérifiée dans le GUI (rapport de 19:04).
- **Point 3 — « décider »**, quatre choix de David : statuts dans un fichier à
  part (`generator/state/et_si_dossiers.json`) ; « Adopter » écrit l'entrée
  dans `queue.yaml` (portée et intensité exigées), l'injection reste à part ;
  « injecté » calculé à la lecture (`event_instances/`, queue,
  `needs_review.yaml`), jamais stocké ; ligne de commande d'abord.
  `et_si_dossiers.py` (nouveau) + `patch_s27_v817.py` (11 remplacements) :
  chaque simulation enregistre date, version, empreinte du bloc YAML,
  scénarios, passe, rapport et entrée commune ; refus si simulation
  partielle, hypothèse modifiée, entrée déjà dans la queue ou événement déjà
  dans le vault. Queue écrite par `save_queue_with_template()` (en-tête modèle
  conservé, vérifié chez David). Test Genève : simulé → aperçu → adopté, en
  attente → décision annulée, queue restaurée depuis `.bak_et_si`.
- **Panneau GUI « ⚖️ Décider »** (`patch_s27_gui_decider.py`, quatre fichiers,
  `.bak_gui_decider`, simulateur v8.17.1) : route
  `/api/et_si/decider/<action>` ; « Annuler la décision » retire elle-même de
  la queue l'entrée adoptée (même id et source `et_si_<id>`). Premier essai
  refusé par `node --check` : node de l'iMac trop ancien pour `||=`, syntaxe
  déjà présente dans `app.js` → le patch ne vérifie plus que la fonction
  ajoutée dans ce cas. Vérifié dans le GUI, aller-retour compris.
- **Panneaux de fichiers** (demande de David : l'éditeur gêne la lecture) :
  `patch_gui_obsidian_panneaux.py` (`.bak_obsidian`) — titre d'un `.md`
  cliquable vers Obsidian dans tous les panneaux ; `patch_gui_lien_seul.py`
  (`.bak_lien_seul`) — option `lien_seul` (nom du fichier seul ; `.yaml` →
  Visual Studio Code par la route `/api/ouvrir_vscode`), activée pour les
  deux panneaux du simulateur. Vérifié chez David.

---

## ✅ S27 (application réelle et phase 4) — Genève appliquée à la main, v8.18, v8.19, `appliquer_et_si.py` — 13 et 15 octobre 2026

*Clos comme chantier de code ; la suite (test réel de la phase 4, reste de
Genève, S19, amplitude des chocs, banc breakdown) est dans S27 de
`BACKLOG_ACTIF.md`.*

**13 oct — Genève (`destruction_geneve_2076`, breakdown) appliquée pour de
vrai** (point 1 du 12 oct), étape par étape :
- **Adoption** (19:01, régionale, majeure), puis **injection** après deux
  aperçus : le premier tirage détruisait « le bunker des institutions
  résiduelles », contre le *Moniteur de l'Ordre* qui y siège en 2098 ;
  description de l'entrée retouchée dans `queue.yaml` (« Seul le complexe
  enterré de Genève-Bunker résiste », `.bak_bunker`). Fiche injectée : bunker
  intact, « matrice » absente du récit. Statut « injecté » vérifié ;
  `trace_injection.py` : gouvernance +6 sur 2 ans, effet net +0,3 en 2098,
  identique à la simulation.
- **Lecture du rapport corrigée** : deux « Genève-Bunker » — l'instance
  `geneve_bunker_institutions_breakdown` (*Palais des Fantômes*, disparaît) et
  la zone `geneve_bunker_institutions` (passe en_declin). Décision : le lieu
  survit, l'institution disparaît.
- **Tri de David** : étapes 17-24 (ruptures ⚠ des Archives) et tous les
  possibles sautés ; étapes 2, 10, 11 (effets lointains, +0,3 seulement), 15
  (contredisait l'alliance des Milices) et 16 sautées.
- **S24 — doublon des Archives Neutres** traité avant les relations :
  `fusionner_doublon_instance.py` (nouveau) ; gardé
  `archives_neutres_de_geneve_breakdown` (48 citations contre 25) ; 17 fichiers
  redirigés, 0 citation restante ; fiche et archétype `archives_neutres_geneve`
  dans `_a_supprimer/` ; conflit Factions Propagandistes (alliées à l'une,
  opposées à l'autre) tranché en opposition des deux côtés ; réciprocité +4 / +4.
- **Zone** en_declin (`changer_statut_zone.py`, nouveau ; corps régénéré) ;
  **trajectoires** (`changer_trajectoire.py`, nouveau) : Archives émergent →
  résiduel, Tour BCUC, Résidu AMSC et Palais des Fantômes transformé →
  disparu, `annee_fin` 2057 / 2061 → 2076 (`--ecraser-annee-fin` : une date
  antérieure faisait disparaître l'entité avant l'explosion) ; **relations**
  (`retirer_relations.py`, nouveau) : les 3 disparues retirées de 30 fiches.
  `validate.py` : 0 / 0 / 0 après chaque étape.
- **Constat qui a décidé la suite** (« l'outil doit être exhaustif », David) :
  la liste d'application ne contient que ce que l'IA a remarqué, ne transmet
  rien à l'injection, ignore l'état réel des fiches. Arrêt du déroulé manuel ;
  phase 4 plutôt que les étapes 26-59 une par une.
- Incident : terminal bloqué par une commande `python3 -c` très longue →
  convention : un petit script plutôt qu'un long one-liner ; plus de `mv` dans
  les commandes (David place les fichiers).

**15 oct — code** :
- **v8.18** (`patch_s27_v818.py`, 4 + 6 remplacements, `.bak_v818`) :
  `faits_imposes` (contraintes, sort de chaque acteur, zones changées) ;
  bloc « FAITS IMPOSÉS » à l'injection ; « Propagation via la matrice » →
  « Effet propagé aux autres variables », sans nommer le mécanisme ; ⚠ sans
  rejet (`verifier_faits()`).
- **Banc de rejeu** : 21/27 ; diagnostic : caches breakdown indexés sur un vault
  modifié, pas une régression (les 4 couples hors breakdown conformes sous
  v8.18). Passe de la peste rafraîchie (≈ 0,10 $) mais sans lecture IA (cache
  de lecture périmé lui aussi : les effets de breakdown ont changé avec
  l'injection de Genève) → non comparable. Genève retirée du banc.
- **v8.19** (`patch_s27_v819.py`, `.bak_v819`) : opérations structurées par
  simulation (`generator/state/et_si_application/<id>.json`) ; vérifié sans IA
  sur `fusion_commerciale_2038`.
- **`appliquer_et_si.py`** (phase 4) : règles validées par David — n'appliquer
  qu'une hypothèse injectée ; ⚠ sautées par défaut ; possibles jamais
  appliqués ; disparition = retrait exhaustif des relations ; `annee_fin` d'une
  disparue = année de l'élément ; réciprocité opposition prioritaire. Testé sur
  un faux vault (homonyme, trajectoire changée, `annee_fin` remplie, rupture
  non déclarée, relance sans effet, refus hors « injecté »).

---

## ✅ S27 (parcours complet) et S19 (rupture) — phase 4 en réel, panneau « Parcours », étape ⑤, carte, v8.20 → v8.25 — 16 au 21 octobre 2026

*Clos comme chantier de code ; les restes (essais de carte sur le vrai
vault, Genève, banc breakdown) sont dans S27 de `BACKLOG_ACTIF.md`.*

**17 oct — phase 4 en réel et GUI** :
- `appliquer_et_si.py` : check-list `et_si_<id>_reste_a_faire.md`
  (`--reste-a-faire`, `patch_s27_reste_a_faire.py`, `patch_s27_reste_titre.py`).
- **Mourmansk** (`explosion_brise_glace_murmansk_2081`, reference, choc) :
  premier test réel complet (simulée, adoptée, injectée, appliquée).
- Panneau **🧭 Parcours de l'hypothèse** (`patch_s27_gui_appliquer.py`,
  `patch_s27_gui_parcours.py`, nouveaux `et_si_statut.py` et `et_si_injecter.py` —
  injection d'UNE hypothèse, pas de toute la queue).

**17 oct — S19, option B** (`patch_s19_moteur_rupture.py`,
`patch_s19_chaine_rupture.py`, `patch_s19_retouches.py`) : `mode: rupture` lu sur
les fiches d'événement par le vrai moteur ; non-régression 0/72 ; simulateur
v8.20 (forces et `mode_impose: rupture` imposés, persistance permanente) ;
injection qui écrit `mode: rupture` ; phase 4 qui l'exige. **Atlantique**
(`effondrement_circulation_atlantique_2067`, reference, `carte: non`) appliquée
de bout en bout. `banc_amplitude.py` : **décision A**, `GAIN_CHOCS` inchangé ;
règle « choc = s'estompe, rupture = change le monde ».

**17-18 oct — étape ⑤ « À la main »** (`et_si_main.py` ; `patch_s27_gui_main.py`,
`patch_s27_categories.py` (v8.21), `patch_s27_phrases.py`,
`patch_s27_articles.py`) : entités vers la file (catégorie proposée ou devinée),
règle de lore, phrases (relecture IA de la fiche d'événement, réécriture,
Remplacer / Ignorer), articles (repérage IA, aucune écriture), commandes de fin.
Faux positifs de l'IA (« déjà dominante », « renforce », « omission ») : consignes
« états avant / après, états des entités citées, en cas de doute ne relève rien »
et filtre `vraie_contradiction`. Article manquant (« collectifs de pêcheurs
inuit ») : recherche par forme approchée. Mise en page : « ⛶ Agrandir », frise et
cartes colorées, poignée violette formulaire / sortie pour tous les scripts,
indications « terminal » traduites (`patch_s27_largeur.py`, `patch_s27_poignee.py`,
`patch_s27_visuel.py`, `patch_s27_form_resizer.py`, `patch_s27_indications.py`).
Menu « et si » rangé dans « Entités & événements — Création »
(`patch_s27_menu_et_si.py`).

**18-21 oct — carte** :
- `occupation_bresil_2029` (reference, nouvelle zone `bresil_occupe`) : a montré
  que le bouton « créer une zone » retire le pays des sous-zones (São Paulo ITA et
  SPAAR sans territoire, introuvables ensuite par
  `reparenter_sous_zones_orphelines.py`) et que la lecture IA proposait une autre
  carte. **v8.22** (`patch_s27_carte.py`) : carte enregistrée pour la phase 4,
  carte IA écartée quand l'hypothèse fixe la carte ; phase 4 : `absorber` /
  `nouvelle_zone` par `ZoneRepository`, sous-zones d'un seul pays gardées et
  rattachées, remise en l'état sur échec. Étape ⑤ « 🗺️ Carte »
  (`patch_s27_carte_main.py`) : sous-zones à plusieurs pays (laisser, déplacer
  entière, tracer), zones vidées, nouvelle zone ; contrôle de la géographie dans
  « Pour finir » (un petit appel IA, pas gratuit).
- `reunification_ecosse_2070` (reference, absorber + zone vidée) : écrite sur une
  branche git jetable (`essai_carte`), vérifiée (`zones_pays.json`, géographie,
  validate 0 / 0 / 0, étape ⑤), puis défaite. Corrections :
  `patch_s27_carte_retouches.py` (`.bak_appliquer` refait à chaque écriture —
  celui de la géographie datait du 26 sept ; type d'origine gardé ; aperçu qui
  annonce la carte), **v8.23** (`patch_s27_termes.py` : fiches à relire limitées
  au territoire qui change de mains et à ses villes, 40 → 2 lignes),
  `patch_s27_journaux.py` (journaux d'une zone vidée : garder en exil ou retirer
  de `journaux.yaml`), **v8.24** (`patch_s27_zone_entite.py` : nouvelle entité
  qui nomme le pays rattachée à la zone d'arrivée), **v8.25**
  (`patch_s27_libelles.py` : catégorie, carte écartée en premier, « hors carte »).
- Incident : après une resimulation, l'Écosse a été adoptée et injectée sur
  `main` ; rien d'appliqué, défait par `git checkout` et suppression de 2 fiches.
- Décisions : journaux A / B ; hypothèses Brésil et Écosse gardées comme
  exemples, jamais adoptées.

---

## ✅ S27 (clôture) — banc breakdown, restes de Genève, première carte réelle (Pacte de Tabriz), finitions du parcours — 23-24 octobre 2026

*S27 est clos comme chantier. Ce qui reste à valider à l'usage est dans S30 de
`BACKLOG_ACTIF.md` ; mode d'emploi : manuel §3quinquies ; déroulé :
`HANDOFF_24_OCTOBRE.md`.*

**23 oct — bouton Carte (hors S27, noté le 19 oct)** : `ZoneRepository.assign_pays`
(« absorber » et « créer ») écrivait toujours `type_entite: pays` ; il reprend
désormais le type déjà présent dans la fiche (zone N1 d'abord, `pays` par défaut).
`patch_carte_type_entite.py`, vérifié sur copie temporaire par
`test_patch_carte_type_entite.py` (Écosse, `region_administrative` gardé en
« absorber » et en « créer »).

**23 oct — S27.3, banc de rejeu rebâti** : les deux couples breakdown étaient
périmés (0/11 lots en cache : vault changé depuis leur passe). Peste
(`peste_pulmonaire_2043`) relancée en réel puis réexportée ; Genève
(`destruction_geneve_2076`, déjà appliquée, un slug attendu fusionné) **retirée
du banc** (`reference.json.bak_geneve`). Le rejeu a révélé 3 faux positifs de la
passe (NexCore 2051, RPDA 2091, Exode du Midwest 2044 : « date trop tardive »
alors que rien ne l'empêche) → **passe v9.6**, contrôle mécanique « date de la
fiche contestée » (`patch_s27_dates_contestees.py`, sans changer les versions de
consigne, cache valable) ; garde-fou « fait matériel » (destruction, « n'existe
plus ») testé sur 3 contre-exemples. **Banc 23/23, priorités 6/6.** Commit
`eabab05`.

**23 oct — S27.2, restes de Genève** : l'étape ⑤ ne s'ouvre pas pour Genève
(appliquée à la main, pas de fichier d'opérations) → traité hors panneau.
Fiches disparues réécrites au passé : AMSC/BCUC (`patch_s27_amsc_passe.py`,
directeur « nommé en 2089 » → 2072, relations du corps alignées sur le
frontmatter), Tour BCUC et Palais des Fantômes (`patch_s27_geneve_passe.py`,
avant/après dans `need_action/geneve_fiches_au_passe.md`). Trois règles de lore
breakdown (`regles_lore_geneve.py`, premières règles du scénario). Aucun article
de breakdown concerné ; résumé du scénario régénéré (Genève n'y figure pas :
portée régionale, hors des 10 événements retenus).

**23-24 oct — S27.1, Pacte de Tabriz (`pacte_tabriz_2058`, breakdown)**, première
vraie hypothèse qui change la carte : l'Iran passe de `zone_golfe_levant` à
`arc_eurasien_central`. Candidat choisi avec `scan_candidats_carte.py` (lecture
seule). Bloc corrigé avant adoption (breakdown seul, choc durable, bloc
`geographie`, forces 10/8/6). Après adoption, faits imposés et acteurs des
propositions écartées retirés de l'entrée (`et_si_retirer_faits.py`) ; deux faits
ajoutés à la main (frappes de 2026, Tabriz habitée) après un aperçu qui inventait
une frappe en 2057. Injection réelle propre. Phase 4 : **bug** — le contrôle final
exigeait « Iran » mot pour mot sur les sous-zones (« Île de Kharg, Iran ») et
remettait toute la carte en l'état → lecture par mots
(`patch_s27_carte_sous_zones.py`) ; carte appliquée, Kharg et Ispahan–Fordow
rattachées, Ormuz (Oman/Iran) laissée sous le Golfe. Étape ⑤ : règle de lore
`iran_dans_arc_eurasien_2058` ; entités Veilleurs d'Ormuz (zone corrigée à la main
vers l'Arc) et Alliance des Ports Caspiennes (instance créée **sans bloc d'impact**
après deux échecs de plafond — décision : laissée ainsi) ; 7 passages d'articles
signalés, 7 faux positifs. Contrôle de géographie : rien sur le Pacte.

**24 oct — finitions** :
- Règles de lore manquantes de Mourmansk (`murmansk_transit_arctique_disparu_2081`)
  et de l'Atlantique (`circulation_atlantique_pas_de_redemarrage_2098`) ; fiche
  Murmansk Transit Arctique au passé (`patch_s27_murmansk_passe.py`). Vérifié :
  Genève était la seule hypothèse injectée sans phase 4.
- Doublon « Tour Bcuc » retiré de la règle de Genève (`.bak_bcuc`).
- **Relecture IA des articles** : territoires des zones dans le prompt, filtre du
  conditionnel (`patch_s27_relecture_articles.py`), puis faits limités à ce qui
  est **appliqué**, entités inchangées écartées, rang qui monte sans mot de
  déclin écarté (`patch_s27_relecture_appliquee.py`, `VERSION_ARTICLES`
  v3-appliquee). Tabriz : 7 → 3 → 0 passage ; 3 vraies contradictions de test
  gardées.
- **Plafond d'impact** des entités custom : force ramenée au plafond au lieu
  d'échouer (`patch_s27_plafond_impact.py`).
- **Localisation** : territoires des zones dans le prompt
  (`patch_s27_localisation_territoires.py`) — insuffisant seul (Mistral-small
  gardait le Golfe) → contrôle mécanique du **pays du lieu**
  (`patch_s27_localisation_pays.py`) : zone corrigée vers l'unique zone N1 qui
  porte le pays, sinon « ambigu ». Vérifié en réel sur les Veilleurs d'Ormuz.
- **Tri dès l'injection** : `et_si_injecter.py --plan / --sauter / --inclure`,
  choix gardés dans `<id>.sauter.json` et repris par l'étape ④
  (`patch_s27_sauter_avant_injection.py`), champs à l'étape ③ du panneau
  (`patch_s27_gui_sauter.py`). Choix de Tabriz enregistrés à la main
  (`[3, 4, 9, 11]`).
- **Fiches des entités disparues** : `fiche_au_passe.py` (aperçu IA + avant/après
  retouchable, puis `--apply`), lancé automatiquement par l'étape ④, rubrique
  « ⏳ Fiches des entités disparues » à l'étape ⑤, case dans la check-list
  (`patch_s27_checklist_au_passe.py`, `patch_s27_gui_au_passe.py`).
- Décisions : point 6 (étape ⑤ pour une hypothèse appliquée à la main) clos sans
  code ; S27.4 (anomalies de données) versé dans S24 ; S27.5 (optionnel) versé
  dans S30 ; S30 « à valider à l'usage » ouvert.
- Documentation mise au propre le 24 oct : backlog actif réduit à l'ouvert,
  manuel complet réécrit en mode d'emploi, récits déplacés dans
  `USER_MANUAL_HISTORIQUE.md`.

---

*Le 24 octobre 2026, `BACKLOG_ACTIF.md` a été réduit aux seuls points ouverts.
Les chantiers clos qui y figuraient encore en résumé (1 Hyphan, 2/2bis Carte,
4 zones suspectes, S3, S6, S7, S10, S12, S13, S16, S17, S22, S26, S27) ont leur
détail dans ce fichier : tableau des chantiers clos (septembre) ou sections datées
(octobre).*


## ✅ S24 (partiel) — Doublons d'entités et géographie, 24 octobre 2026 (soir)

*À ajouter à la fin de `BACKLOG_ARCHIVE.md`. Restes ouverts : `BACKLOG_ACTIF.md`,
S24.*

**Méthode.** Le backlog listait 5 cas ; un scan en lecture seule
(`scan_doublons_lore.py`, noms identiques ou proches à 85 % dans un même
scénario, plus auto-références et conflits alliance/opposition) en a relevé 21
sur 825 instances. Chaque paire a été jugée sur `type_dans_scenario`,
`role_dans_scenario` et `localisation` avant toute fusion. Règle de choix de la
fiche gardée : l'archétype partagé avec d'autres scénarios, sinon le sens qui
réécrit le moins de fichiers (aperçu des deux sens). Après chaque fusion :
`fix_alliances_oppositions.py --reciprocite-seule --ignorer-exclus
--resoudre-conflits` (opposition prioritaire), puis retrait à la main des
auto-références et des conflits internes, `validate.py`, commit.

**Vrais doublons fusionnés (12 cas, 13 fusions).**
- eco_communalism : Amazônia Viva (garder `consortium_amazonia_viva`, archétype
  des 5 autres scénarios) ; Arc Septentrional (`confederation_communs_arc_septentrional`) ;
  Bassins Vivants (`confederation_bassins_vivants` : 18 fichiers contre 53) ;
  Terrafond (`reseau_terrafond_bassins` : 15 contre 36 ; localisation « Vallée
  de l'Ourthe » abandonnée) ; Trame Mnemos (`reseau_mnemos`) ; Réseau
  Fennoscandien (`reseau_assemblees_fennoscandien`).
- breakdown : triplon Rust Belt (`mouvement_des_communes_du_rust_belt`) ; Hanse
  Baltique (`hanse_baltique_breakdown`).
- fortress_world : Rust Belt ; Pacte des Forteresses Souveraines
  (`alliance_blocs_souverains`).
- new_sustainability : Tribunal Algorithmique de Bruxelles.
- reference : RGMS (`institutions_multilaterales_survivantes`).

**Faux doublons (acteurs distincts, souvent opposés).** Pas de fusion ; un nom
changé, slug inchangé : `amazonie_consortium_viva_reference` → BioPatente
Amazonas (entreprise de biopiraterie face à la coalition autochtone) ;
`amazonie_pacte_vert_fortress_world` → Label des Sanctuaires Souverains (lobby
de certification) ; `campements_seuils_fermes_fortress_world` → Les Campements
des Checkpoints (réfugiés ; « Les Seuils Fermés » reste aux millénaristes) ;
`institut_des_seuils_demographiques_new_sustainability` → Observatoire Mondial
des Dynamiques Démographiques (OMDD) (« Seuil » reste à l'IA) ;
`trame_bioclimatique_breakdown` → Trame Bioclimatique — les Arcs Orphelins
(« Cicatrices Vertes » reste au Massif Central) ; `mouvement_racines_vivantes_breakdown`
→ Les Racines Vivantes (décision de David : nébuleuse distincte de sa branche
occitane `occitanie_racines_meres_breakdown`). Autres faux positifs laissés
tels quels : deux Bureaux des Territoires Résiduels (Washington / Nova Genève),
deux divisions Nexus BioSyn, Consortium Énergétique Baltique / Opaques,
Friches / Racines / Bassins Vivants en eco_communalism.

**Géographie.**
- breakdown : `hanse_baltique` — le parent `arc_eurasien_central` était juste
  (il porte les pays baltes et l'Allemagne) ; c'est `origine_reelle`, réduite à
  la Pologne (autre N1), qui déclenchait l'alerte → Estonie, Lettonie, Lituanie,
  Allemagne ajoutées, Pologne gardée en débordement. Uruguay →
  `argentine_pampas_autonome`. Grand São Paulo (`sao_paulo_rpda`), rangée sous le
  Nordeste → zone N1 (zone sinistrée) ; rédactions générées. Brésil de
  `amazon_pacte_gardiens` : portion « bassin amazonien et Centre-Ouest ».
- new_sustainability : Brésil partagé (portions « hors bassin amazonien » /
  « bassin amazonien ») ; `manaus_rvc` (et `manaus_antenne_consortium`) et
  `belem_consortium_amazonia` déplacées sous `reseau_vivant_continental`.
- reference : l'Asie centrale avait bien une zone (`zones_grises_globales`) ;
  l'entrée groupée était illisible pour le contrôle → scindée en trois pays.
  Paraguay (Chaco) retiré de `sertao_nordeste_bresilien`.
- fortress_world : zone `bureau_territoires_residuels` → `bureau_territoires_residuels_washington`
  (le rapport d'impact du bouton ✏️ ne visait bien que la fiche de Washington).
- `geographie/breakdown_avant_test.md` (premier commit, jamais lue par le code)
  rangée dans `_a_supprimer/geographie_obsolete/`.

**Pièges rencontrés.**
- `fusionner_doublon_instance.py` v1 réécrivait l'événement portant le même
  slug que l'instance retirée (`communes_rust_belt_zones_libres`) : fichiers
  restaurés depuis `.bak_fusion`. Il laissait aussi la fiche gardée alliée à
  elle-même, et une fiche citant la gardée en alliance et en opposition. →
  **v2** du 24 oct (testée sur mini-vault).
- `fix_alliances_oppositions.py` : pas d'`--apply` (sans `--dry-run`, il
  écrit) ; sans `--reciprocite-seule`, il relance une passe IA sur des fiches
  sans rapport.
- `scan_doublons_lore.py` ne voit que les noms proches (`hanse_baltique`
  absent du scan).

**Dépôt.** 543 sauvegardes `.bak*` étaient suivies par git → règle `*.bak*`
dans `.gitignore`, `git rm --cached`, puis suppression du disque (1 358 fichiers ;
aucun script ne relit un `.bak`, vérifié par grep).

## ✅ S28.1 — Analyse structurelle (MICMAC) et révision de la matrice d'influence, 25 octobre 2026

*À ajouter à la fin de `BACKLOG_ARCHIVE.md`. Suites ouvertes : `BACKLOG_ACTIF.md`,
S28 et S19.*

**Point de départ.** Piste n° 1 de S28 (6 oct) : passer `influence_matrix.md` au
crible de la méthode MICMAC (Godet, LIPSOR) pour vérifier que les variables
pilotes sont bien motrices et repérer des leviers cachés. La piste venait d'une
comparaison avec la Red Team Défense, qui pointait le manque de surprise
d'Ourrassol ; la même discussion jugeait l'espace absent de la grille, alors
qu'il s'agit de `frontieres_du_systeme` (établi ce jour). Pour le calcul, la discussion
signalait aussi le paquet R ISMtools ; il n'a pas servi, le calcul tenant en
quelques lignes de Python.

**Constat.** L'ancienne matrice était symétrique (65 paires sur 66 de poids
identique dans les deux sens) et pleine (les 132 liens possibles). Chaque
variable influençait donc autant qu'elle dépendait ; seules la criticité
(`systemic_criticality`, multiplicateur ×0,7 à ×1,6 sur tous les liens sortants)
et les 3 amortisseurs à −1 créaient des leviers. Une matrice MICMAC réaliste est
asymétrique, et creuse là où un effet ne passe que par une variable
intermédiaire.

**Méthode retenue.**
- Trois sources confrontées pour chaque lien dirigé : propositions de Claude
  avec justification, matrice Excel préliminaire de David
  (`analyse_structurelle_V1.xlsx`, feuille `MAT_INIT` : 41 variables notées 0/1,
  colonne = source, 48 % de liens, la moitié réciproques), liens déclarés dans
  les fiches (`influences` / `influenced_by`, 69 liens sur 132).
- Regroupement de l'Excel en 12 variables, corrigé d'après les sous-variables des
  fiches : urbanisation en démographie, alimentation en énergie
  (`systemes_alimentaires`), espace et planètes en `frontieres_du_systeme`. Note
  agrégée = part des liens présents entre deux groupes.
- Un lien absent des fiches n'est pas supprimé d'office : les listes ne
  recensaient que les liens principaux et celles de gouvernance et territoires
  étaient vides. Chaque lien « à examiner » a été tranché par David.
- Validation dans l'**Atelier de la matrice** (page privée,
  https://claude.ai/artifact/WgAxTF4arr9aRB5w7F9vxf) : un lot de 11 liens par
  variable source, curseur, étoile de la variable, plan influence / dépendance
  recalculé en direct, poids enregistrés dans la page et relus par Claude.

**Décisions de David.**
- `frontieres_du_systeme` désigne l'espace (orbite, exploration, industrie
  spatiale, colonisation, ressources spatiales), et non les limites planétaires.
- Systèmes productifs et travail : variable primordiale (capitalisme et
  communisme au XIXᵉ siècle, esclavage, prolétariat). Liens sortants relevés vers
  valeurs (0,75), gouvernance (0,75), géopolitique (0,6), territoires (0,75) et
  démographie (0,7). Classée relais fort : elle reçoit aussi fortement
  (technologie, énergie), ce qui correspond à l'exemple de la révolution
  industrielle.
- MICMAC compte la force des liens en valeur absolue : un amortisseur est une
  influence. Le premier calcul, signé, classait à tort les productifs en
  « dépendante ».
- 34 poids retouchés dans l'Atelier, dont 30 relevés ; démographie nettement
  renforcée (valeurs 0,95, gouvernance 0,9, territoires 0,85, économie 0,8).
- 7 liens coupés : gouvernance, valeurs, santé et technologie → climat ;
  santé → énergie ; territoires → espace ; climat → technologie.
- La matrice devient la seule source des liens ; les fiches n'en gardent qu'une
  vue générée.
- `variable_type` des fiches (moteur / relais / réactive) gardé comme intention
  de conception, distinct du classement MICMAC (option b).
- `K_COUPLAGE` inchangé (0,05).

**Résultat.**
- `influence_matrix.md` : 125 liens, 9 paires symétriques sur 66 ; polarités,
  lags, `temporal_weight` et `feedback_role` inchangés ; statistiques et tableaux
  du corps régénérés.
- Classement avec criticité : motrices technologie et climat ; relais
  géopolitique, énergie, productifs, économie ; dépendantes gouvernance et
  territoires ; autonomes démographie (à la limite), espace, santé, valeurs.
  Sans criticité, la matrice crée désormais ses propres leviers (technologie,
  climat, démographie motrices).
- Moteur : ρ(|K·C|) 0,42 → 0,34 ; niveaux 2098 déplacés d'au plus 1,2 point
  (énergie en `reference`), 49 niveaux sur 72 de 0,1 point ou plus.
- Fiches : listes de liens retirées de l'en-tête (lues par `loader.py` mais
  jamais utilisées ; aucun script n'envoie le corps des fiches à l'IA) ;
  section 2 générée (liens ≥ 0,5, sens « aggrave » / « amortit », liens
  réciproques).
- `validate.py` : au plus 132 liens, aucune variable isolée.

**Outils.** `micmac_matrice.py`, `appliquer_matrice_validee.py`,
`regenerer_position_fiches.py`, `patch_s28_validate.py` ; données
`documentation/matrice_validee.csv` et `documentation/niveaux_avant_s28.json`.

## ✅ Corrections rapides du 25 octobre 2026

- **S30, cosmétique** : `et_si_injecter.py --plan` affiche « · » pour une
  opération déjà faite (alerte commençant par « déjà »), « ⚠ » pour les seules
  vraies alertes. Vérifié sur `pacte_tabriz_2058`.
- **S24, `audit_signatures.py`** : les fichiers `_*.md` sont exclus des deux
  boucles ; les 6 faux positifs de `_index.md` ont disparu.
- **S19, `undo_custom.py`** : `_recalculer_total_registre()` (même calcul que
  pour les signaux) appelé au retrait d'un événement, avec sauvegarde ;
  comparaison exacte du slug en 3ᵉ colonne au lieu d'une sous-chaîne. Registre
  vérifié avant patch : 643 entrées, total déjà synchronisé.

---

## Session du 30 octobre 2026

### S19 — Signaux faibles propagés par la matrice (clos le 30 oct)
- **Constat** : les 10 signaux de `signaux_custom/` (22 entrées, une par
  variable visée) avaient tous `propagation_via_matrice: false` : chacun
  agissait sur ses variables sans se diffuser dans le réseau.
- **Lecture de `dynamique.py`** : le drapeau est lu par entrée
  (`chocs_depuis_donnees()`) ; un choc `true` alimente la composante couplée
  `x_net` à pleine force ; un choc `false` reste dans la composante locale
  `x_loc` (superposition exacte). Aucune propagation partielle n'existe :
  l'option « ~30 % » aurait demandé du code, pour un effet d'environ 1,5 %.
  Le double comptage (signal qui vise déjà la variable voisine) est
  négligeable : une variable reçoit ≈ K × poids × criticité ≈ 0,05 × 0,8 × 1,3
  ≈ 5 % de l'écart de sa voisine, avec retard.
- **Options** : a) tout à `true` ; b) garder `false`. **Choix de David : a**,
  par cohérence avec la définition d'un signal faible (transformateur par
  combinaison).
- **Appliqué** : 22 entrées passées à `true` (`sed`) ;
  `patch_s19_signaux_propagation.py` (aperçu / `--apply`, `.bak`) modifie
  `inject_custom_signals.py` : exemple JSON du prompt à `true`, consigne
  « toujours true » (règle du 30 oct), défauts du code (écriture de la fiche,
  développement) à `True`.
- **Mesure** (`mesure_niveaux.py`, référence
  `documentation/niveaux_avant_s19_signaux.json`) : 62 niveaux sur 72 bougent
  d'au moins 0,1 point, 1,1 au plus (fortress_world
  `systeme_economique_redistribution` +1,1). Sens cohérent avec la polarité des
  signaux par scénario : vers la crise en fortress_world, breakdown et
  reference ; vers l'apaisement en new_sustainability, policy_reform et
  eco_communalism.
- `K_COUPLAGE` non recalé (aucune injection depuis le 25 oct) ; son commentaire
  dit désormais ρ ≈ 0,34.

### S28.1 — `coupling_intensity` examiné (30 oct)
- Lu par aucun calcul ni prompt : chargé par `loader.py`, transmis par
  `snapshot.py`, jamais relu ; `export_prompt_veille.py`,
  `extract_state_logic.py` et `inject_custom_signals.py` ne font que contourner
  ses clés en wikilink (`[[slug]]`, refusées par `yaml.safe_load`). Le manuel ne
  le mentionne que pour ce nettoyage.
- Donnée de valeur : 2 à 4 partenaires par scénario, différents d'un monde à
  l'autre et cohérents avec la `state_logic` (ex. énergie : géopolitique 92 en
  fortress_world, technologie 92 en new_sustainability, territoires 85 en
  eco_communalism). Limites : palmarès et non matrice complète, sens du lien
  non précisé.
- Décision : gardé ; deux usages notés au backlog (prompt des articles,
  conseillé ; moteur, avec S28.2).

### Petits chantiers du 30 oct
- **S21** : `patch_s21_prompt_livres.py` ajoute au prompt d'extraction de
  `veille_livres_api.py`, après « seulement des faits observés qu'il
  rapporte », la consigne des deux pièges (recommandation de l'auteur ≠
  observation ; grand programme d'État, plan national ou investissement massif
  ≠ marginal, sauf effet inattendu et encore marginal rapporté par l'extrait).
  `verifier_flux_rss.py --apply` : 16 flux sur 31 sources, 1 nouveau écrit dans
  `sources_signaux_faibles.yaml`.
- **S20** : `patch_s20_yaml_append_entete.py` — `/api/yaml/append` (`gui/app.py`)
  met de côté le bloc de commentaires et de lignes vides du début du fichier
  avant `yaml.dump`, puis le remet en tête (marque `PATCH_S20_ENTETE`). Testé sur
  copie (deux ajouts successifs) ; à confirmer en réel.
- **S24** : `reparer_bloc_metadonnees.py` → 0 article. Scan de géographie :
  l'alerte Pologne de `hanse_baltique` persiste ; deux autres incohérences
  relevées (voir backlog).
- **S14** : alertes `sao_paulo_megapole` disparues.
- `.obsidian/graph.json` retiré du suivi git (réécrit par Obsidian à chaque
  ouverture).

---

## Clos le 31 octobre 2026

- **S24 — bloc `===METADONNEES_PUBLICATION===` resté dans un article** : regex
  d'extraction d'`api.py` exigeant `===FIN_METADONNEES===` ; un bloc non fermé ou
  tronqué (retry de longueur, `MAX_TOKENS` 4000) restait dans le texte. Correctif
  préventif (aucune trace de l'article de septembre) : fin facultative, toutes les
  occurrences retirées, bloc tronqué → champs partiels jetés et retry ciblé
  (`patch_s24_bloc_metadonnees.py`, `patch_s24b_bloc_tronque.py`, commit
  `8aeb5af`). `reparer_bloc_metadonnees.py` ne sert plus qu'à l'existant.
- **S24 — `generate_journaux.py --update`, rédactions factices** : le fallback
  écrivait « Édition <zone> » vide, bloquait `--update` et écrasait un bon journal
  en mode complet. Supprimé : zones ratées absentes et listées, parse JSON tolérant
  (récupération partielle d'une réponse tronquée), nouvel essai zone par zone,
  logs `llm_json_echec_journaux_*`, `journaux.yaml.bak`
  (`patch_s24_journaux_fallback.py`). `clean_fallback_journaux.py` ne sert plus
  qu'aux restes antérieurs.
- **S20 — reprise d'injection partielle « ne couvre pas un échec par exception »** :
  point caduc, déjà traité par `patch_s22_exception_signal.py` (5 oct). Trou voisin
  corrigé : interruption (Ctrl-C, SIGTERM) → file réécrite après chaque idée,
  variable en cours restaurée, reprise produite, plus de signal en double sous
  `_2` (`patch_s20_interruption_signaux.py`, commit `19e7e53`).
- **S24 — `_slugify()` : ø, æ, œ, ß, ł, đ, ı → `_`** : 10 copies de la fonction,
  dont deux couplées exprès à `api.py` (`export_revues.slug_pipeline`,
  `reattribuer_signatures.py`). Module commun `generator/slugs.py` (translittération
  puis NFD), 9 copies déléguées (`patch_s24_slugs_unifies.py`, commit `68d3d23`) ;
  audit (`audit_slugs_s24.py` : 7 slugs abîmés dans le lore sur 44 noms) ;
  migration (`migrer_slugs_s24.py` : 4 entités + 4 instances renommées, 9 articles,
  18 journalistes, 472 remplacements dans 144 fichiers, `documentation/Old/`
  exclu). Entités renommées : `communautes_rurales_autogerees_des_noeuds_de_survie`,
  `enclaves_industrielles_de_bergen_tromso`, `les_gardiens_des_noeuds_hybrides`,
  `reseau_des_metropoles_noeuds`. Laissés : `export_revues.slugify()` (URL),
  journalistes au nom inventé par l'IA hors `journaux.yaml`.
- **S23 — trois sources des noms de réseaux** : concordantes (journaux.yaml =
  `RESEAUX` par construction ; `JOURNAL_PROFILES` ne fournit son nom qu'en repli
  ultime). Alignés : « L'Ordre du Territoire » → « L'Ordre Zonal » ; posture
  fortress_world pro-pouvoir rendue valable pour tous les blocs
  (`patch_s23_profils_reseaux.py`).
- **Backlog** réorganisé en trois parties (A bugs et vérifications, B
  développement, C enrichissement) ; règle : partie A vide avant l'enrichissement
  en volume.
- **S30 / A1 — tests réels du simulateur sur la branche jetable `test-s30`**
  (après-midi) : `reunification_ecosse_2070` (absorber, zone vidée) puis
  `occupation_bresil_2029` (nouvelle zone, sous-zones), étapes ① à ⑤, lecture IA et
  passe exhaustive. Vérifiés en réel : Sauter / Inclure à l'étape ③ (avec et sans
  élément retiré de l'entrée : « 7 » a retiré un fait et un acteur), repris à
  l'étape ④ ; Carte — zone vidée et ses journaux (garder / garder en exil / aperçu
  du retrait / retirer), création d'une `nouvelle_zone`, sous-zones à un seul pays
  rattachées (une sous-zone de niveau 3 suit son parent), « déplacer entière » une
  sous-zone à plusieurs pays (Bassin Amazonien : Bolivie, Colombie, Pérou comptent
  alors dans la zone d'occupation) ; étape ⑤ — Remplacer / Ignorer une phrase. Non
  couvert : rubrique « Fiches des entités disparues » et aperçu « au passé » (aucune
  entité ne disparaît dans les deux exemples). Retour sur `main` : rien ne reste
  (commits jetables `1bcedbd`, Brésil sur la branche).
- **S30 — événement resté dans la zone quittée** : l'injection (③) précède la carte
  (④) ; `occupation_bresil_2029_reference` restait dans `ameriques_multipolaires`.
  `appliquer_et_si.py` relocalise `localisation.zone` vers la cible après la carte
  réussie, annoncé dans l'aperçu (`patch_s30_relocaliser_evenement.py`, `3ff62d7`).
  Testé sur vault factice.
- **S30 — faits imposés ignorés sans alerte** : « l'Écosse fait de nouveau partie du
  Royaume-Uni » remplacé par l'UOC sur deux tirages ; Consortium censé décliner
  devenu tuteur (simulation d'injection). `verifier_faits` ne regardait que
  « reste » et « matrice ». `inject_custom_events.py` : `verifier_contraintes()`,
  appel IA sur les faits `contrainte` / `change` / `zone`, une réécriture puis ⚠
  (`patch_s30_faits_contraintes.py`, `7ef4462`). Testé avec IA simulée ; cause en
  partie dans l'hypothèse (le Royaume-Uni n'existe plus comme acteur en reference,
  l'UOC couvre la zone).
- **S30 — citations réécrites par la passe exhaustive** : 3 phrases « obligatoires »
  introuvables mot pour mot à l'étape ⑤ (« protocole d'urgence climatique et
  sécuritaire » pour « écologique » ; « autorité renforcée… » pour « autorité morale
  accrue mais des capacités coercitives insuffisantes » ; « modèle de São Paulo »
  pour « modèle pauliste »). Le contrôle ne comparait que 120 caractères.
  Désormais : extrait entier ; sinon vraie phrase de la fiche (`extrait_ia` garde la
  citation) et changement en possible (`patch_s30_extrait_exact.py`, `3e01837`).
  Testé sur les trois phrases réelles ; les réponses en cache sont recontrôlées.
- **S30 — réciprocité non annoncée** : « Fichiers modifiés : 7 » à l'étape ④, mais
  `fix_alliances_oppositions.py` (tout le scénario) a aussi modifié
  `institutions_multilaterales_survivantes_reference` (ancienne asymétrie). Bloc
  « Réciprocité » dans l'aperçu (`patch_s30_apercu_reciprocite.py`, `e773378`),
  aligné sur `--ignorer-exclus` (`patch_s30_reciprocite_exclus.py`, `c1db74b` :
  sans lui, 15 fausses alertes en fortress_world dues aux personnages en réserve).
  Validé sur le vrai vault : 1 asymétrie en reference, breakdown,
  new_sustainability ; 0 ailleurs.
- **S30 — affichage** : titres d'articles entourés de « » en double ; libellé
  `acteurs_hint` « passe exhaustive » même sans passe ; aperçu ④ listant
  `sao_paulo_spaar` (qui suit son parent) parmi les sous-zones rattachées
  (`patch_s30_affichage.py`, `64b4027`). Décision : « émergent → déclinant » reste
  non signalé (échec précoce plausible).
- **Conventions** : sorties dans `~/Documents/Ourrassol_sorties/` (plus le Bureau),
  commandes depuis la racine du vault ; git 2.17 → `git checkout`, pas `git switch`.

---

## Clos le 1er novembre 2026

- **S30 / A1 — test réel des fiches d'entités disparues** sur la branche jetable
  `test-s30b` (commit jetable `3a79654`), hypothèse jetable `chute_holdfast_2072`
  (reference, `carte: non` : évacuation et saisie des Citadelles du Sud-Pacifique en
  2072). Entité choisie pour sa petite taille : `holdfast_reference` (19 occurrences,
  6 relations, trajectoire « résiduel ») ; écartée : le RGMS (78 fichiers). Vérifiés
  en réel : lecture IA (Holdfast → disparu ; Ergo-Wian et les consortiums survivent,
  contraintes respectées), passe exhaustive (193 fiches, 0 obligatoire), Adopter
  (régionale, faible), injection (contrôle des faits imposés : « 6 contrôlé(s), 0 non
  respecté(s) » ; localisation Christchurch), étape ④ (`trajectoire: disparu`,
  `annee_fin: 2072`, 12 retraits de relations dans 7 fiches, réciprocité sans
  conflit, `validate` 0 erreur, aperçu « au passé » lancé tout seul), étape ⑤
  (rubrique « ⏳ Fiches des entités disparues », « Écrire dans la fiche » : toutes les
  copies remplacées, frontmatter et corps ; `signes_distinctifs` n'existe qu'une fois
  dans la fiche). Non couvert : relocalisation de l'événement (pas de carte),
  citations de la passe (aucune obligatoire).
- **Erreur de procédure** : numéros de Sauter donnés à l'étape ③ depuis la liste
  d'application du rapport ① au lieu de la liste de l'étape ④ (numérotée autrement) ;
  le fait « Holdfast disparaît » et Holdfast comme acteur retirés de l'entrée, le
  fonds groenlandais gardé. Sans conséquence (la contrainte principale restait dans
  l'entrée ; sauts corrigés à l'étape ④ : Sauter 2, 6, 10, 13). D'où le correctif
  « Liste » ci-dessous et la routine du backlog.
- **S30 — `fiche_au_passe.py` sans contexte réel** : les étapes ④
  (`appliquer_et_si.py`) et ⑤ (`et_si_main.py`) passaient
  `--contexte "<data.get('nom') or id> (<année>)"` ; le JSON d'application n'a pas de
  `nom` → « CE QUI S'EST PASSÉ : chute_holdfast_2072 (2072.0) ». L'IA inventait la fin
  (« chute de la dernière citadelle », « ruines oubliées » au lieu de « saisies,
  sites publics »). Correctif dans `fiche_au_passe.py` seul : un contexte qui désigne
  une hypothèse de `et_si/hypotheses.yaml` (id ou nom, suffixe « (année) » ignoré)
  est remplacé par nom, date, description et contraintes ; un contexte libre reste
  tel quel (`patch_s30_contexte_au_passe.py`, `c5c093d`). Vérifié sur Holdfast :
  « évacuation et la saisie des dernières citadelles par les autorités de l'Arc
  Indo-Pacifique ».
- **S30 — étape ③, effet des sauts invisible sans IA** : « Liste de l'étape ④ »
  (`--plan`) ignorait Sauter / Inclure ; seul « Simuler l'injection » (appels IA)
  montrait les retraits. `et_si_injecter.py --plan` lit désormais `--sauter` /
  `--inclure` : ✓ / – par ligne (⚠ écartés par défaut compris), numéros absents
  signalés, « Retiré de l'entrée à l'injection » ; `gui/app.py` transmet les champs
  à l'action « liste », `gui/static/app.js` les envoie (`tri3()`)
  (`patch_s30_liste_sauts.py`, `patch_s30_liste_sauts_js.py`, `2af6ba1`). CLI
  vérifiée sur `pacte_tabriz_2058` ; GUI à voir au prochain cas réel.
- **S30 — « Fiches à relire » trop larges** : « Réseau » (mot à majuscule du nom de
  l'entité) → 12 zones sans rapport (Terrafond, Väinälä, capteurs…). `MOTS_GENERIQUES`
  (`simuler_et_si.py`) ne contenait que des mots d'événement et d'État ; ajout d'une
  quarantaine de mots qui ouvrent les noms du vault (Réseau, Conseil, Consortium,
  Pacte, Arc, Bloc, Fin, Dissolution…) (`patch_s30_mots_generiques.py`, `53d4b18`).
  Termes Holdfast : Citadelles, Holdfast, Indo-Pacifique, Sud-Pacifique ; Tabriz :
  Tabriz, Iran, Golfe Persique (plus « Pacte »).
- **S30 — « Réponses rejetées car mal formées (22) »** : réponses bien formées mais
  sans objet (relation déjà présente, relation à rompre absente du vault, trajectoire
  inchangée). Rendu de la passe exhaustive : « Propositions sans objet, écartées » et
  « Réponses rejetées car mal formées » séparées (`et_si_exhaustif.py`,
  `patch_s30_sans_objet.py`, `e3eca50`). Testé sur copie.
- **S30 — bloc « Réciprocité » trié par fiche** : l'opposition ancienne RGMS →
  consortiums de données (C4) passait en « complétées par réciprocité des
  opérations » parce que l'opération 12 touchait la fiche du RGMS. Tri par relation :
  un ajout vient des opérations si sa source est touchée ET ne citait pas déjà la
  fiche sur disque (`appliquer_et_si.py`, `patch_s30_recip_par_relation.py`,
  `98dc31b`). Testé sur fiches factices reproduisant le cas.
- **Fausse alerte** : « années disparues : 2098 » de l'aperçu au passé — attendu
  quand la fiche décrivait 2098 au présent.

---

## Clos du 2 au 11 novembre 2026

**B3.1 — couplages marquants dans le prompt des articles** (`patch_b31_liens_marquants.py`,
`.bak_b31liens`) : une ligne « liens marquants dans ce scénario » (issue de
`coupling_intensity`) ajoutée à côté de `state_logic` / `dominant_dynamics`. Aucun
chiffre du moteur ne bouge.

**B4 — brouillon de règle de lore, termes multiples** (`patch_b4_termes_regle.py`,
`patch_b4_termes_regle2.py`, `.bak_b4termes`, `.bak_b4termes2`) : le brouillon propose
le nom complet, le nom court, le sigle et le slug d'entité. À observer à la première
hypothèse réelle qui fait disparaître une entité.

**Unification « et si ? » — porte unique** (`.bak_u2a` … `.bak_u2f`, `.bak_u2h`, `.bak_u3a` … `.bak_u3d`) :
- **U2a-U2g** : type d'hypothèse `signal` (règles : force ≤ 10, 6 scénarios, une force
  par variable, polarité ±1 par scénario, durée entière ≥ 1, date entière entre l'année
  en cours et 2097, ni rupture, ni carte, ni portée / intensité) ; valeurs imposées
  injectées par `impacts_imposes`, `date_imposee`, `via_matrice_impose`.
- **U2h** : champ `lieu` (→ `zone_hint`) et `contraintes` transmises à l'IA du signal
  (bloc « FAITS À RESPECTER … »), dans `inject_custom_signals.py` et `simuler_et_si.py`.
  Correspondance avec l'ancien formulaire : Thèmes à privilégier = variables des
  impacts ; Nombre de thèmes max = nombre d'impacts ; Persistance = `persistance:` ;
  Année d'apparition = `date:` ; Ancrage géographique = `lieu:` ; Contraintes =
  `contraintes:`.
- **U3a** : veille 🔭 → « et si ? » (bouton « ✨ Envoyer vers « et si ? » », statut
  `en_hypothese` avec `hypothese_id` / `hypothese_type`).
- **U3b** : Articles → « et si ? » (même bouton ; type événement / signal).
- **U3c** : date, scénario(s) et mode imposés depuis l'article
  (`appliquer_imposes`, options `--date --scenarios --mode`).
- **U3d** : case « effet établi en 2098 » (`--effet-plein` : durée = max(1, 2098 − date)
  sur tous les impacts).
- **Test réel (7 nov)** : veille 🔭 → `ia_autorite_spirituelle_2026` → adopté →
  injecté comme signal `chatbots_guides_spirituels_2026` ; `validate.py` 0 erreur,
  0 avertissement. Chiffres Pew corrigés à la main dans
  `signaux_custom/chatbots_guides_spirituels_2026.md` et
  `variables/gouvernance_institutions.md` (`.bak_chiffres`).

*Remarque : une `persistance` par défaut `normale` est commune aux deux chemins
(`dyn.PERSISTANCE_DEFAUT`).*


## Clos le 11 novembre 2026 (séance du matin) — Articles → « et si ? » éprouvé en réel, U3e → U3o

*Objectif : zéro manipulation manuelle à chaque promotion d'article. Test réel sur un
article new_sustainability (reportage « Genève, ville-laboratoire… », 24 mars 2098) :
événement `piratage_ecrans_greffes_hepatiques_2098` (8 mars 2098) détecté dans l'article,
proposé, vérifié, ajouté à `et_si/hypotheses.yaml`, simulé (appels IA réels), adopté,
injecté (`event_instances/piratage_ecrans_greffes_hepatiques_2098_new_sustainability.md`
et archétype `evenements/…`), `validate.py` 0 erreur / 0 avertissement. Sauvegardes
`.bak_<tag>` à côté de chaque fichier patché. Commits : `bdb35e1`, `75066b5`, `36c64df`,
`b535f92`, `b212599`, `3df67f5`, `9dffd0c`, `36c2f36`, `022681b` (tous poussés).*

**Nettoyage préalable** : premier signal d'essai (`ia_therapeutique_remboursement_debat`,
validé par erreur dans le commit `75066b5`) retiré avec `undo_custom.py --slug … --type
signal --execute` (commit `36c64df`).

**U3e — date d'un événement : année + mois, jusqu'en 2098** (`patch_u3e_date_evenement.py`).
Format `année + mois/100` (`2098.03`), plafond 2098.12 pour un événement ; un signal reste
entier, plafond 2097. La fiche d'instance garde `date_label` (« 8 mars 2098 »). Bornes
levées dans `hypothese_depuis_texte.py`, `simuler_et_si.py`, `inject_custom_events.py`,
`gui/app.py` (`--date` accepte année.mois) et `app.js` (menu des mois). **Règle** : un
événement ne peut pas être postérieur à l'article qui le raconte (borné côté interface).
Le moteur n'a jamais eu de limite à 2097 pour les événements ; seule la couche
proposition / interface en avait une. Effet chiffrable d'un événement de mars 2098 :
négligeable par nature (le moteur travaille en années flottantes).

**U3f — détection des événements de l'article** (`extraire_evenements_article.py`,
route `POST /api/articles/extraire_evenements`, `patch_u3f_extraction_evenements.py`).
Un appel IA (structured_strict) lit le texte complet et liste ≤ 8 événements : description
fidèle, citation recopiée mot pour mot (vérifiée), année / mois, nature (propre / passé),
badge « déjà connu » (comparaison avec `event_instances`, `hypotheses.yaml` et
`evenements_cites`). Contrôles mécaniques : événements postérieurs à l'article écartés,
années 2025-2098, citation introuvable signalée, date relative (« janvier dernier ») marquée
« déduite ». Dans « Articles → et si ? » : bouton « 🔎 Détecter les événements de
l'article », choix par bouton radio, date et mois **verrouillés** sur l'événement choisi
(case « forcer la date » pour déverrouiller), « Proposer » refusé tant qu'aucun événement
n'est choisi (les signaux gardent l'ancien chemin par le chapô).

**U3g — simulateur** (`patch_u3g_simuler.py`) : mots génériques ajoutés à `MOTS_GENERIQUES`
(« Centre », « Tous », « Toutes », « Santé », « Régénératif ») pour des « Fiches à relire »
moins bruyantes ; une date de mesure antérieure à l'apparition **dans la même année**
(2098 < 2098.03) est ramenée à année + 0,12 au lieu d'une erreur.

**U3h — correction ponctuelle de la fiche** (`patch_u3h_fiche_piratage.py`, à ne pas
réutiliser) : description, conséquences, réalisation et note de cohérence réécrites d'après
l'article ; acteur `grille_aria_new_sustainability` ajouté. L'IA d'injection avait inventé
des réactions des autorités, un « débat mondial », des « consortiums privés » et rattaché
Santé pour Tous aux « réseaux de désobéissance algorithmique » (qui, dans l'article,
désignent le Dispensaire des Grottes). Cause : elle ne voit que la description et les faits
imposés, jamais le texte de l'article.

**U3i + U3k — la citation exacte de l'article devient un fait imposé**
(`patch_u3i_citation_imposee.py`, `patch_u3k_nettoyage_citation.py`). Option
`hypothese_depuis_texte.py --citation=…` ; `gui/app.py` la transmet ; `app.js` l'envoie
seulement si `citation_ok`. Après la réponse de l'IA, la citation (nettoyée des guillemets
« » et des astérisques Markdown) est ajoutée en tête des `contraintes` (4 au maximum :
l'excédent de l'IA est retiré avec avertissement ; rien n'est ajouté si une contrainte la
contient déjà). Elle devient fait imposé de l'injection et est contrôlée sur le récit.
Vu en réel : avertissement « citation de l'article ajoutée aux faits imposés ».

**U3j — sélection de texte dans le panneau Articles** (`patch_u3j_selection_panneau.py`) :
un clic document hors tableau / panneau désélectionnait l'article ; un glissement de
sélection commencé dans le panneau et relâché ailleurs vidait toute la fiche. On retient
désormais où le bouton a été enfoncé.

**U3l + U3m — note de cohérence en texte brut dans le corps des fiches**
(`patch_u3l_note_coherence_corps.py`, `patch_u3m_rattrapage_notes.py`). Le gabarit de
`inject_custom_events.py` utilisait `{note}` (version YAML) dans le frontmatter **et** le
corps ; le corps reçoit maintenant `{note_md}` (texte brut sur une ligne). Rattrapage de
2 fiches : `greve_generale_corridors_eurasiens_policy_reform`,
`revolution_travail_sahel_numerique_policy_reform`.

**U3n — message « Fiches à relire »** (`patch_u3n_message_termes.py`) : « Aucun pays ni nom
propre à chercher » ne s'affiche plus quand des termes ont été cherchés sans qu'aucune fiche
les cite (« Aucune fiche ne cite les termes cherchés (…) »).

**U3o — blocage des doublons** (`patch_u3o_blocage_doublon.py`) : « Proposer » refuse un
événement marqué « déjà connu », sauf case « créer quand même un doublon (effets
cumulés) » (apparaît seulement dans ce cas, se décoche à chaque choix). Garde-fou serveur
inchangé : un ajout de même nom ou même description qu'une hypothèse existante est refusé.
Limite connue : la détection « déjà connu » est le jugement de l'IA.

*Remarques* : le contrôle `node --check` échoue sur l'`app.js` du dépôt (`||=` ligne ~6790,
Node ancien) : sans rapport avec les patchs, l'écriture a lieu avant le contrôle et il ne
faut pas restaurer la sauvegarde. Un test d'injection d'un signal depuis un article n'a pas
été rejoué ce jour.

## Clos le 11 novembre 2026 (séance du soir) — extracteur filtré, passage de l'article à l'injection, U3p → U3za

*Suite directe de la séance du matin, sur le même article new_sustainability (« Genève,
ville-laboratoire… », 24 mars 2098, fichier
`articles/new_sustainability/20260823_150758_new_sustainability_societe_article_24mars2098.md`).
Points clos de B9 : « Extracteur d'événements : plans et débats » et « Passer plus de
contexte de l'article à l'IA d'injection ». Quatre événements injectés en réel pour les
tests, chacun corrigé ensuite à la main d'après l'article. `validate.py` 0 / 0 à chaque
étape. Sauvegardes `.bak_<tag>` à côté de chaque fichier patché. Commits : `4bed262`
(U3p-U3r), `1a822ef` (U3s-U3v, code), `26e615f` (données Grottes), `52000d5` (U3w-U3za,
code), `bfc8276` (données 2039 / 2044).*

**U3p — filtre mécanique des plans, projets et débats** (`patch_u3p_filtre_plans.py`,
`extraire_evenements_article.py`). Fonction `motif_non_evenement()` appliquée après la
réponse de l'IA : écarte un candidat dont la description cite une année postérieure à
l'article, qui contient un marqueur de projet (« en préparation », « devrait »,
« envisage », « d'ici 20… », « à l'horizon », « sera lancé »…), ou qui s'ouvre sur un plan
/ programme / débat sans verbe d'accomplissement. Avertissement « écarté (plan / projet /
débat) : <motif> » ; clé JSON `ecartes` (ignorée par la GUI). Vérifié en réel : le Plan de
Régénération Territoriale 2099-2120 est écarté (« mentionne l'année 2099 »).

**U3q — citations sans guillemets doublés** (`patch_u3q_guillemets_citation.py`) :
`_nettoyer_citation()` retire les astérisques et les guillemets « » / “ ” / " " qui
entourent **toute** la citation (pas les guillemets internes). Vérifié en réel : une seule
paire à l'affichage. Reste : une citation dont le guillemet ouvrant n'est pas fermé dans la
phrase de l'article (conférence de presse du 12 mars) s'affiche encore « « « … » » (A2).

**U3r — statistiques de tendance et citations tronquées** (`patch_u3r_statistiques_citations_tronquees.py`) :
écarte une citation contenant « [...] », « […] » ou « … » (passages recollés) et une
statistique de tendance (verbe d'évolution chiffrée + durée : « augmente de 22 ans depuis
2040 »). Vérifié en réel.

**U3s — passage de l'article transmis à l'IA d'injection** (`patch_u3s_contexte_article_injection.py`,
`inject_custom_events.py`, `_texte_contexte_article()`). La citation (fait imposé U3i, ≥ 8
mots) est retrouvée dans `articles/<scénario>/*.md` (comparaison sans accents ni
ponctuation, un seul article) ; le prompt de l'étape 2 reçoit le paragraphe, le précédent
et le suivant (≤ 2 800 car.) et la règle « reprendre acteurs, lieux, chiffres tels quels,
n'inventer ni réaction, ni débat, ni acteur, ni sigle ». Seulement pour le scénario de
l'article ; jamais bloquant. Vérifié sans IA (`u3s_test1.txt`, paragraphe 11/21) puis en
réel (ligne `[contexte article] … (paragraphe 6/21)` aux deux essais). Défauts cosmétiques
laissés (A2) : titre = nom de fichier (pas de clé `titre` dans l'en-tête des articles),
ligne `---` dans le passage.

**U3t — sobriété et contrôle des citations** (`patch_u3t_sobriete_citations_article.py`) :
premier test réel de U3s (ouverture du dispensaire des Grottes, 2042) : passage bien
transmis, mais l'IA a romancé (scène du 12 octobre, déclaration prêtée au Dr Elias Voss,
mortalité −12 % au lieu de −45 %, Hub Nairobi-Kigali) à cause du schéma « 3-4 lignes
vivantes ». Avec un passage : description « sobre », pas de paroles prêtées hors passage,
pas de date plus précise ni de chiffre ou détail absent ; contrôle mécanique
`_citations_absentes_u3t()` (citation « … » ≥ 4 mots absente de l'article → ⚠). Vérifié
sans IA sur le vrai article (seule la fausse déclaration de Voss signalée).

**U3u, U3v — fiches des Grottes corrigées** (ponctuels, à ne pas réutiliser) :
`arrets_dispensaire_grottes_2098_new_sustainability` (localisation `afrique_continentale`
→ `geneve_lacus_cgai`, libération après la pétition de 120 000 Genevois ajoutée, source
« Réseau d'Information Ouvert » et nom du scénario retirés, conséquences sans « débat ») ;
`ouverture_dispensaire_regeneratif_geneve_2042_new_sustainability` (décor inventé retiré,
`date_label` 2042, OMS Étendue retirée des acteurs). *Rectificatif* : l'unité mobile, la
fibrose pulmonaire, les greffes de peau et les UV résiduels **sont** dans l'article (grep
initial au singulier) ; leur retrait reste justifié car l'article les place en 2098, pas en
2042. Réellement inventés : 12 octobre, pluie, bâtiment, déclaration de Voss, financement
OMS Étendue + CPBE, −12 %, Nairobi-Kigali.

**U3w — faits de l'article exigés, nom du scénario, conséquences sobres**
(`patch_u3w_faits_article_sobriete.py`). Constat (arrestations des Grottes) : libération
omise sans alerte, car le contrôle des faits imposés juge « respecté » un fait non
mentionné. Le fait qui est une phrase de l'article est marqué `[ARTICLE]` dans
`verifier_contraintes` (omission d'un élément essentiel = non respecté ⇒ réécriture ; même
appel IA). Consigne : jamais le nom d'un scénario dans la description ou les conséquences ;
conséquences limitées à des tensions ou tendances déductibles (ni débat, ni réaction
d'autorité ou de médias, ni chiffre nouveau). Avertissement mécanique
`_noms_scenario_u3w()`.

**U3x — filtre plus précis** (`patch_u3x_filtre_plans_precision.py`) : faux positif U3p
(« Lancement du programme Écoles Résilientes », événement de 2089, écarté à tort) : la règle
plan / programme / débat ne vaut plus que si la description **commence** par ce nom (après
les articles) ; trou U3r (« Réduction de 45 %… en une décennie ») : « réduction »,
« hausse », « croissance », « recul », « grimpe » ajoutés. Vérifié en réel.

**U3y — l'événement raconté à sa date** (`patch_u3y_evenement_a_sa_date.py`). Constat
(accords OMS 2039) : l'article est au présent de 2098 ; avec « tirées du passage », l'IA a
recopié tout le paragraphe dans la fiche de 2039 (dispensaire de 2042, unités mobiles
d'« aujourd'hui ») et inventé « automne 2039 ». Consigne : seulement l'événement choisi,
tel qu'il se produit à sa date, sans recopier le passage, sans fait postérieur ni
« aujourd'hui » ; `date_label` = l'année seule si le passage ne donne ni mois ni saison.
Avertissement `_anachronismes_u3y()` (année postérieure ou « aujourd'hui » dans réalisation
/ description). Vérifié en réel sur le quai Wilson (2044) : aucune année postérieure,
`date_label: 2044`.

**U3z, U3za — fiches 2039 et 2044 corrigées** (ponctuels) :
`accords_oms_regulation_mondiale_2039_new_sustainability` (description ramenée à 2039, nom
« Accords de 2039 sur les pouvoirs de régulation mondiale de l'OMS », `date_label` 2039,
portée globale ; l'archétype garde l'ancien nom d'affichage) ;
`reamenagement_quai_wilson_2044_new_sustainability` (APRC développée à tort en « Autorité
Planétaire pour la Régénération Climatique » — dans l'article, l'APRC est l'organisme
d'Amara Diallo-Svensson —, files d'attente de 2098 transposées, digues, port, glaciers,
migrations inventés ; description, réalisation, conséquences réécrites).

*Enseignement de la séance* : chaque consigne réduit l'invention sans la supprimer ; la
cause de fond est que le schéma d'injection exige des textes longs même quand l'article ne
donne qu'une mention. Suites en B9 (longueur proportionnelle au passage, contrôle des
sigles et noms propres, refus des simples mentions).

## Clos du 12 au 14 novembre 2026 — « et si ? » porte unique : fiche sans invention, entités, suggestions, fermeture des accès directs, U3aa → U3bf

*Séance longue, sur le dépôt du vault (commit final `3ae0304`, U3aq → U3bf ; U3aa → U3ap commités
auparavant). Points clos de B9 : « source mince → invention » (partie fiche), « Entités dans
« et si ? » » (étape 2 de l'ordre), « Fermer les accès directs » (étape 5), modes Auto remplacés
par des suggestions. `validate.py` 0 / 0 aux étapes de commit. Sauvegardes `.bak_<tag>` à côté
de chaque fichier patché.*

**Fiche d'événement d'article sans invention.**
- **U3aa** (`patch_u3aa_fiche_depuis_article.py`, `inject_custom_events.py`) : `realisation` et
  `description_complete` = description de l'hypothèse ; `consequences` = formule fixe ;
  `note_coherence` = renvoi à l'article + citation ; `date_label` = l'année seule sauf mois ou
  saison présents dans l'article ; contrôle ⚠ sans IA des noms propres et sigles absents de
  l'article et des noms du vault.
- **U3ab** : `nom` / `evenement_cle` écartés de la description reformulés (jamais bloquant au
  dernier essai). **U3ac** : le fait `[ARTICLE]` n'est plus contrôlé (récit remplacé).
- **U3ad** : dates 2098.xx dans la Passe exhaustive et la Lecture IA (`et_si_exhaustif.py`,
  `simuler_et_si.py`).

**Panneau « Et si ? ».** **U3ae** textes et messages ; **U3af** signal : options payantes
grisées, étapes ④ et ⑤ masquées ; **U3ag** étape ⑤ apparaît après « Appliquer »,
« sans passe exhaustive » devenu information ; **U3at → U3av** encadré « 📄 Description de
l'hypothèse » sous la liste (route `/api/et_si/fiche`) ; **U3ap** menu regroupé (Ajouter au
monde / Sources / … / Entretien replié, « Outils directs (ancien, avancé) » replié).

**Entités dans « et si ? »** (option A, sans simulation chiffrée).
- **U3ah** `create_entities_and_instances.py` : refus mécanique d'un slug déjà pris, « doublon
  détecté » non corrigeable, mode `--idea '<json>'` ; **U3aj** type `entite` ; **U3ak**
  doublons à l'étape ① (erreur : slug existant ou même nom ; ⚠ : entités proches) ; **U3al**
  parcours vérifié → adopter → injecter (`et_si_dossiers.py`, `et_si_injecter.py`,
  `et_si_statut.py`) ; **U3am** une idée sans `etat` ne produit plus `etat_ref: None` ;
  **U3an** frise à 3 étapes dans la GUI ; **U3ao** liste « … (entité) ».
- **U3aw** `annee_debut` (2026-2098) respectée de bout en bout (contrainte dure dans le
  scénario de référence, `annee_ref` dans la fiche) ; vérifié en réel (2068-2070).
- **U3ax** `et_si_supprimer.py` (hypothèses d'entité non injectées ; 11 supprimées pour être
  régénérées avec la date) ; **U3ba** extraction de localisation relancée après l'injection ;
  **U3bb** `et_si_lot.py` + « 📦 Traiter plusieurs entités d'un coup » (route
  `/api/et_si/lot/lister`) ; **U3bc** ⚠ sans gravité masqués dans le lot.
- **U3be** (`patch_u3be_entites_vers_et_si.py`) : la Lecture IA (étape ⑤) crée des hypothèses
  d'entité (rôle et raison repris tels quels, sans IA) au lieu d'écrire `queue.yaml` ; l'onglet
  Articles gagne « comme entité ». Essayé en réel (proposition valide, ajout).

**Suggestions à partir des lacunes.** **U3aq** bloc « 💡 Suggestions » (`suggerer_lacunes.py`,
route `/api/et_si/suggerer`) ; **U3ar / U3as** « Traiter les N en lot » (Proposer puis Ajouter
si ni erreur ni avertissement) ; **U3ay** année / `annee_debut` dans les suggestions. Essayé en
réel : 5 entités ajoutées d'un coup. **U3bd** (suggestions de signaux) écrit et testé sur copie,
**non appliqué** : la veille 🔭 couvre le besoin.

**Fermeture, nettoyage, confirmations.** **U3ai** accès directs fermés (code mort Articles et
veille retiré, injection directe en 410) ; **U3bf** routes `/api/edition/articles` et
`/api/edition/injecter_evenement` supprimées, commentaire « Promouvoir » périmé remplacé ;
**U3as, U3az, U3bf** `confirm()` bloqué dans le navigateur de David → double-clic `armer2()`
(Injecter, Annuler, Adopter, Appliquer, 9 actions de l'étape ⑤, veille « Remettre à trier »,
« Utiliser cette idée », « Proposer »).

**Tests réels.** Trois entités injectées de bout en bout (Dr Ananya Rao, Gouvernance IA de
l'Archipel pétrolier, Territoire autonome de Karachi-BioSyn : 6 instances chacune), localisation
complétée ; deux entités par le lot ; Lecture IA → hypothèse d'entité
(`alliance_des_territoires_froids_europeens`, non adoptée) ; Articles → entité validée ;
« Adopter » vu en réel puis annulé (`fusion_commerciale_2038`).

*Enseignement de la séance* : une seule porte rend les parcours comparables, et la prévention
(la fiche reprend la source) vaut mieux que la relecture. Suites : B9 (wild cards, source mince
suite, sort des « Outils directs »).

---

## Clos le 15 novembre 2026 — wild cards (étape 3 de l'unification), force par scénario, U4a → U4f

*Séance d'une journée. Début : suppression de `HANDOFF_11_NOVEMBRE.md` commitée (`a6d486a`,
le handoff est rangé dans `documentation/Old/`), puis tout poussé (`main` = `origin/main`).
Cadrage avec David, puis patchs U4a, U4c, U4d, U4d2, U4d3, U4d4, U4f, tous appliqués (U4b
abandonné). Sauvegardes `.bak_u4*` à côté de chaque fichier patché. Point clos de B9 : « Modes
automatiques + wild cards » (étape 3 de l'ordre du 7 nov), sauf les restes listés en B9
(U4d5, U4e, Passe lente).*

**Cadrage (décisions de David).**
- Une wild card est un **événement** marqué `wild_card: true` (pas un 4ᵉ type), en mode
  **rupture** ; elle peut contredire les fiches et les tendances, **jamais les règles de lore**
  (option 1 de la question b) ; elle peut toucher **plusieurs scénarios**.
- Plafonds : 3 par scénario, 10 ans d'écart, entre 2030 et 2090, 3 à 6 impacts ; force 25-35.
  Option **B** (après l'essai du volcan) : la règle reste ; une wild card change le **monde
  entier pour de bon** (découverte, percée), pas une catastrophe régionale passagère.
  Option **b** (force par scénario) : 25-35 dans au moins un scénario, 10 au moins partout.
- Suggestions par un bouton ⚡ séparé des lacunes, case ⚡ pour ses propres idées, jamais en lot.
- Simulation : Passe exhaustive obligatoire ; brouillon de règle de lore proposé d'office à
  l'étape ⑤ et badge ⚡ décidés, **non faits** (U4e, en B9).
- **U4b abandonné** (point k, choix A puis abandon) : en lisant `dynamique.py`, le frein près des
  bornes ne vise presque pas une rupture (ni `GAIN_CHOCS`, ni plafond de 15 points ; seule la
  forme `tanh` de `reference_deplacee()`) ; gain attendu : quelques points au milieu de l'échelle
  (+27 → +30 pour une force 30 à 50) ; près de 100, rien ne peut monter.

**Patchs.**
- **U4a** (`patch_u4a_wild_card_controles.py` ; `simuler_et_si.py`, `hypothese_depuis_texte.py`) :
  constantes `WILD_CARD_*`, `est_wild_card()`, `controle_wild_cards()` (quota, écart, rejetées
  exclues via `et_si_dossiers.statut`), contrôles dans `verifier_hypothese()`, refus de simuler,
  champ `wild_card` de la liste du GUI, ligne ⚡ du rapport ; ✨ Proposer `--wild-card` ; **bug
  latent d'`annee_debut`** (`h[cle] = v` dans `normaliser_entite`) retiré. Vu en réel : bloc fautif
  → quatre ✗, 24 hypothèses existantes inchangées.
- **U4c** (`patch_u4c_wild_card_simulation_injection.py` ; `simuler_et_si.py`, `et_si_exhaustif.py`,
  `et_si_dossiers.py`, `inject_custom_events.py`) : lecture IA et Passe forcées ;
  `regles_lore_scenario()` et `controle_regles_lore()` (appel IA par scénario, cache
  `state/et_si_regles_lore.json`, échec = blocage) ; consignes « wild card » à la lecture et à la
  Passe ; adoption refusée sans Passe ; injection `wild_card_impose`, `WILD_CARD_FORCE_MAX = 35`,
  `validate_instance(max_delta=…)`, `wild_card: true` dans la fiche, récit « l'événement se
  produit ». Recherche d'un plafond à 25 dans `validate.py` / `loader.py` : rien trouvé.
- **U4d** (`patch_u4d_wild_card_gui.py` ; `suggerer_lacunes.py`, `gui/app.py`, `gui/static/app.js`) :
  `--type wildcard` (3 idées, contrôles en ⚠), bouton « ⚡ Proposer des wild cards », case
  « ⚡ wild card », pas de lot. `et_si_lot.py` inchangé (entités seulement).
- **U4d2** idées improbables mais possibles (1er tirage physiquement impossible) ; année non
  répétée. **U4d3** critère « monde entier, pour de bon », exemples de David ; consigne de
  Proposer « chaque impact est permanent ». **U4d4** l'IA choisit les scénarios de chaque idée
  (tirage précédent : tout en « tous »).
- **U4f** (`patch_u4f_force_par_scenario.py` ; `simuler_et_si.py`, `hypothese_depuis_texte.py`) :
  `delta_level` nombre ou dictionnaire par scénario, `force_sc()`, câblé dans la vérification, les
  chocs, les ruptures, la lecture IA, le rapport, la liste d'application et les entrées
  d'injection ; normalisation par ✨ Proposer.

**Tests réels.** Quatre tirages ⚡ (impossible ; régional ; bon registre en « tous » ; bon registre
et scénarios variés). Blocs : volcan VEI 6 et archées des Mariannes non ajoutés ;
**`shackleton_platinoides_2052`** (fortress_world, reference) ajoutée et simulée (17:37 → 19:44) :
règles de lore 0 contredite, lecture IA, Passe (1 obligatoire, ~75 possibles par scénario),
ressources critiques -29, économie +23 / +17, géopolitique +0,3 (saturée) / +11. Non adoptée
(arrêt décidé par David) : `frontieres_du_systeme` lue comme l'ouverture des blocs, Arctique pris
pour base des missions lunaires.

*Enseignement de la séance* : le cadrage chiffré initial (« toute variable à 25-35 ») a forcé des
idées exagérées ; l'essai réel a fait préciser la nature de la wild card (monde entier, pour de
bon) et ajouter la force par scénario. Suites : B9 (U4d5, U4e, Passe lente, sort de Shackleton).

## Clos le 21 novembre 2026 — wild cards (restes), Large 3 fixé, modifier une hypothèse, U4d5 → U4h2

*Séance d'une journée (matin, puis soir). Le travail du 15 nov avait été commité le matin même
(`b065fa1`, 9 h). Cinq commits, tous poussés : `8ef9ee0` (U4d5, U4d6, U4g), `9537bb6` (U4e),
`7327d2f` (Large 3), `dc33456` (U4h, U4h2, cache de la Passe). `validate.py` : 0 erreur à
chaque commit. Sauvegardes `.bak_<tag>` à côté de chaque fichier patché.*

**Wild cards, restes de B9.**
- **U4d5** (`patch_u4d5_scenarios_depuis_idee.py` ; `hypothese_depuis_texte.py`) :
  `scenarios_depuis_idee()` lit la ligne « Scénarios : a, b. » d'une idée (⚡ ou 💡) et l'impose
  comme `--scenarios` quand aucun n'est donné (pas pour un signal) ; une ligne qui ne contient pas
  que des slugs (raison « Scénarios : pourquoi… ») est ignorée ; scénarios imposés posés AVANT la
  normalisation (les forces par scénario U4f ne gardent que les scénarios couverts ; vaut aussi
  pour les articles). Vu en réel : idée Zéro-R → « ⚠ scénarios repris de l'idée :
  new_sustainability, policy_reform », bloc limité à ces deux scénarios.
- **U4d6** (`patch_u4d6_contraintes_vides.py` ; `hypothese_depuis_texte.py`) : contraintes réduites
  à une date (« En 2058. », « vers 2058.03 ») ou à « Scénarios : … » retirées par
  `normaliser_proposition()`, avec ⚠ (vu au premier essai réel : « En 2058. » recopiée en fait
  imposé).
- **U4g** (`patch_u4g_retirer_shackleton.py`) : `shackleton_platinoides_2052` retirée de
  `hypotheses.yaml` (décision de David : supprimer plutôt que corriger et resimuler) ; 25 → 24
  hypothèses ; rapport `documentation/need_action/et_si_shackleton_platinoides_2052.md` et caches
  de `generator/state/` gardés comme archives de l'essai.
- **U4e** (`patch_u4e_wild_card_etape5_badge.py` ; `et_si_main.py`, `gui/app.py`,
  `gui/static/app.js`) : à l'étape ⑤, le brouillon de règle de lore d'une wild card s'ouvre sur une
  règle « fait établi » (`<id>_fait_etabli`, `a_relire`, termes = noms propres du nom, message
  daté) ; l'hypothèse est lue dans `hypotheses.yaml` (`est_wild_card`). Badge ⚡ dans la liste des
  hypothèses et l'en-tête de la fiche (route `/api/et_si/fiche` transmet `wild_card` ; repli sur
  le libellé « ⚡ » de la liste). Testé sur copie (brouillon accepté par `verifier_regles`) ; GUI
  vu sans régression ; badge et étape ⑤ non vus en réel (plus aucune wild card dans le fichier).
- **Passe lente** (point c) : chiffrée sans appel depuis le cache (Shackleton : ≈ 4 min par lot,
  27 appels, une seule relance en moitiés). Cause : **`mistral-large-latest` pointait vers
  Mistral Large 4** (alias `mistral-large-4`, `mistral-large-4-0` ; réflexion visible sur un appel
  de test : 114 jetons pour `{"ok": 1}`). **`patch_llm_large3.py`** fixe `mistral-large-2512`
  (Large 3, 11 jetons sans réflexion) pour `strict`, `structured_strict` et `creative_souple`.
  Mesure réelle (Passe de `fusion_commerciale_2038`, reference, `--refaire`) : 207 fiches, 14 lots,
  **7 min 35 s**, ≈ 28 s par appel (≈ 10 fois plus rapide), aucun échec. Parallélisme des lots
  écarté (gain d'une dizaine de minutes, risque de 429 et de verrous sur le cache).

**Modifier une hypothèse (B9, « bouton Modifier »).**
- **U4h** (`patch_u4h_modifier_hypothese.py` ; `hypothese_depuis_texte.py`, `gui/app.py`,
  `gui/static/app.js`) : `--extraire` (bloc tel qu'écrit + statut) et `--remplacer` (contrôles
  d'« Ajouter », réécriture à sa place, `.bak_remplacer`, relecture, retour arrière) ; refus si
  l'id change ou si l'hypothèse est adoptée / injectée ; panneau ✨ : ligne « ✏️ Modifier une
  hypothèse existante » (liste + Charger) et bouton « Remplacer dans hypotheses.yaml » (deux
  clics, contrôle de l'id côté navigateur). Lu dans `et_si_dossiers.py` : l'adoption refuse déjà
  une simulation dont l'empreinte ne correspond plus au bloc. Vu en réel : hypothèse adoptée
  refusée ; `extreme_droite_2034` chargée, force 20 → 21 remplacée puis remise à 20
  (`hypotheses.yaml` identique ensuite, `git diff` vide).
- **U4h2** (`patch_u4h2_remplacer_grise.py` ; `app.js`) : « Remplacer » était bien désactivé mais
  semblait actif (pas de style « désactivé » pour `yaml-btn-save`) : classe propre, opacité 0,45.

*Enseignement de la séance* : un alias de modèle (`-latest`) a changé de modèle sans décision ;
il a rendu la Passe dix fois plus lente et touché tous les appels « large ». Toujours fixer une
version explicite dans `TASK_TIER_DEFAULTS`.

## Clos du 22 novembre au 2 décembre 2026 — contrôles de ✨ Proposer, Outils directs retirés, wild card de bout en bout, U4i → U4t

*Deux séances : 22 nov (U4i → U4r) et 2 déc (test de la wild card, U4s, U4t). Les documents du
21 nov ont été commités en début de séance. Huit commits de développement, tous poussés :
`7e4013f` (U4i, U4i2, U4j, U4k), `55943b5` (U4l, U4m, U4n), `c6a581f` (U4o), `a0812bf` (U4p,
suppression de `alliance_des_territoires_froids_europeens`), `11ec444` (U4q), `8174730` (U4r),
`f34ab7c` (U4s), `23991ef` (U4t). `validate.py` : 0 erreur avant chaque commit touchant les
données. Sauvegardes `.bak_<tag>` à côté de chaque fichier patché. Règle respectée : aucun
enrichissement du vault (partie C) pendant ces séances.*

**Chiffres et polarités (B9).**
- **U4i** (`patch_u4i_chiffres_contraintes.py` ; `inject_custom_signals.py`) : consigne « reprendre
  tels quels les chiffres des contraintes » ajoutée au bloc des contraintes ; `controle_chiffres()`
  sur `section7_annotation` et `contexte_injection` (un nombre absent de l'idée et des contraintes
  déclenche une relance ; années 19xx-21xx, nombres collés à un nom et forces signées ignorés ; les
  deux bornes d'une plage comptent). Origine : la paraphrase Pew du 7 nov (« 1 sur 10 / 1 sur 5 »
  devenu « 10-20 % »), retrouvée par les `.bak_chiffres`. **U4i2** (`patch_u4i2_chiffres_trajectoire.py`) :
  `controle_chiffres_trajectoire()`, aucun nombre hors années dans `evolution` / `evenement_cle`.
  Dry-run réel sur l'idée des chatbots thérapeutes : aucun chiffre inventé.
- **U4j** (`patch_u4j_polarites_couvertes.py` ; `hypothese_depuis_texte.py`) : polarités par
  scénario limitées aux scénarios couverts (⚠ « polarité hors scénarios »), consigne du prompt.

**Outils directs (B9, étape 5 de l'unification).**
- **U4k** (`patch_u4k_outils_directs.py` ; `gui/scripts_config.json`, `gui/static/app.js`,
  `simuler_et_si.py`, `appliquer_et_si.py`) : « Injecter des événements » et « Injecter des signaux
  faibles » retirés du menu ; « Créer des entités » devient « Traiter la file des entités
  (fantômes) » (groupe Entretien, `--mode custom` fixe, options `--ancrage-temporel` et
  `--dry-run` seules, file en lecture seule) pour les flux de maintenance
  (`extract_phantom_slugs.py`…). Le texte « nouvelles entités » des rapports renvoie à l'étape ⑤.
- **U4r** (`patch_u4r_nettoyage_u4k.py` ; `gui/app.py`, `gui/static/app.js`,
  `generator/et_si_main.py`) : routes `/api/yaml/append` et `/api/idees/proposer` retirées
  (≈ 110 lignes) ; assistant « ✨ Compléter les autres champs » et ajout à une file retirés
  (`_appendYamlQueue`, `_buildAssistantTexteLibre`, `_carteProposition`, `_remplirYamlForm`,
  ≈ 290 lignes) ; un formulaire de file qui réapparaîtrait refuse l'ajout ; en-tête de la veille et
  `VeilleState.propositions` nettoyés ; message « déjà dans la file » de `et_si_main.py` renvoie à
  « Traiter la file des entités (fantômes) ». Le contrôle `node --check` du patch est sauté quand le
  node local ne lit pas l'`app.js` d'origine (`||=`). Vu sans régression (veille, formulaire de
  série). `idees_vers_queue.py` n'est plus appelé par le GUI (gardé, voir B9).

**Source mince → invention, suite (B9).**
- **U4l** (`patch_u4l_acteurs_propres.py` ; `hypothese_depuis_texte.py`, `suggerer_lacunes.py`) :
  `controle_acteurs_propres()` signale un nom d'instance (≥ 6 caractères) qui n'existe pas dans
  tous les scénarios de l'hypothèse ; erreur pour une wild card (Proposer et Vérifier), ⚠ dans les
  idées ⚡ ; consigne « désigner par la fonction ».
- **U4m** (`patch_u4m_extracteur_incises_anachronismes.py` ; `extraire_evenements_article.py`) :
  champ `mention` (détaillé | incise) — une incise est écartée avec son motif ; consigne
  « description à sa date » ; `anachronismes_u4m()` (aujourd'hui, actuellement, désormais, de nos
  jours, à présent, à ce jour, depuis lors, années postérieures) → ⚠ et champ `anachronismes`. Vu
  en réel : incises écartées sur l'article Kharg-9.
- **U4n** (`patch_u4n_forces_article.py` ; `hypothese_depuis_texte.py`) : événement d'article (hors
  wild card et signal) : 3 impacts au plus, force 12 au plus (`plafonner_article_u4n()`), consigne
  « fait local ou régional ». Vu en réel : force 15 → 12.

**Forces par scénario (B9, wild cards a).**
- **U4o** (`patch_u4o_forces_par_scenario.py` ; `hypothese_depuis_texte.py`) : le prompt explique
  `delta_level` en dictionnaire quand l'intensité diffère NETTEMENT, limité aux scénarios de
  l'hypothèse et justifié ; un dictionnaire proposé pour un signal est ramené à sa plus forte
  valeur (⚠), avant toute normalisation.
- **U4t** (`patch_u4t_ecarts_faibles.py`, 2 déc) : vu en réel (rouille du blé, 18 / 20), l'IA
  utilise le dictionnaire pour 2-3 points d'écart ; `ECART_MIN_PAR_SCENARIO = 3` : un écart de 3
  points au plus est ramené à une seule force (la plus forte), avec ⚠. Testé sur copie.

**Petits points du groupe 2 (22 nov).**
- **U4p** (`patch_u4p_cosmetiques.py` ; `app.js`, `hypothese_depuis_texte.py`,
  `extraire_evenements_article.py`, `inject_custom_events.py`) : « (mois inconnu) » dans le menu
  des mois de l'onglet Articles, date envoyée = année seule ; citation déjà entre guillemets non
  re-citée ; suffixe d'id `_AAAA` réaligné sur la date (`aligner_suffixe_id_u4p()`, `_2` si pris) ;
  libellé « écarté (pas un événement) » ; contexte U3s : séparateurs `---` ignorés, titre lu dans
  le premier titre du corps avant le nom de fichier.
- **U4q** (`patch_u4q_veille_date.py` ; `app.js`) : ✨ Envoyer vers « et si ? » de la veille passe
  la date d'observation comme date imposée (année ; année.mois pour un événement si `2026-03`) ;
  signaux toujours bornés 2026-2097. Vu en réel sans erreur (procès de Hangzhou, `date: 2026`), sans
  écart à corriger.
- Hypothèse d'essai `alliance_des_territoires_froids_europeens` supprimée
  (`et_si_supprimer.py --apply`).
- Clos sans code : colonnes « Réalisation » / « Impact » vides des archétypes injectés (normal :
  29 archétypes sur 32, seuls les 3 anciens écrits à la main les ont) ; U3bd (fichier absent) ;
  perte « l'IA ne peut plus ajouter de variables à un signal » acceptée ; Passe exhaustive en
  parallèle laissée ⚪.

**Wild card de bout en bout (A1, 2 déc, branche jetable `test-u4`).** Zéro-R proposé avec ⚡
(`scenarios: tous`, forces par scénario U4o, aucun acteur nommé), simulé (lecture IA et Passe
lancées d'office ; 15 règles de lore contrôlées, 0 contredite ; 858 fiches relues ; 18
obligatoires confirmés sur 127), adopté, injecté (6 scénarios, `validate.py` valide), ④ appliquée
(49 fichiers, 0 erreur), ⑤ ouverte. Vu en réel : forces de 25 à 35 conservées exactement dans les
6 fiches, `mode: rupture` et `wild_card: true` ; règle « fait établi » et badge ⚡ (U4e) ; refus de
modifier une hypothèse injectée ; liste ④ avec ✓ / – et motifs ; bloc « Réciprocité » trié par
relation. Sans objet : refus d'adoption sans Passe (Passe forcée dans le GUI). Retour : `git add -u`
+ commit jetable sur la branche, `git checkout main`, suppression des 11 fichiers non suivis du test,
`git branch -D test-u4` ; `validate.py` sur main : 32 archétypes, 90 instances, 0 erreur. Branches
`test-s30` et `test-s30b` supprimées le même jour.

**U4s (2 déc, défaut trouvé par le test).** Deux contraintes du Zéro-R nommaient un scénario
(« … mondes coopératifs (new_sustainability) ») ; imposées dans les six mondes, elles ont fui dans
la lecture IA de breakdown et fortress_world, forcé une réécriture à l'injection (fortress_world)
et reparu dans les règles de lore. `patch_u4s_scenarios_nommes.py` (`hypothese_depuis_texte.py`,
`et_si_main.py`) : consigne à l'IA ; `controle_scenarios_nommes_u4s()` refuse un scénario nommé dans
le nom, la description ou une contrainte (slug, ou slug avec espaces ; `breakdown` / `reference`
seulement entre parenthèses ou après « scénario » / « monde ») ; règle « fait établi » : nom entre
guillemets. Vu en réel (bloc de test refusé) ; ✨ Proposer en réel (rouille du blé) : contraintes
sans nom de scénario.

*Enseignement* : un test de bout en bout sur branche jetable trouve ce que les tests sur copie ne
voient pas (U4s). Pour quitter la branche sans emporter les modifications : `git add -u` (jamais
`-A`, qui commiterait `documentation/Old/` puis l'effacerait du disque au retour sur main).

## Clos le 13 décembre 2026 — A1 terminé (Articles → « et si ? », carte S30, petits contrôles), U4u, U4v

*Séance commencée le 2 déc (documents du 2 déc commités, `6670de1` ; bloc 1 sur `test-a1b1`),
reprise le 13 déc (fin du bloc 1, bloc 2 et petits contrôles sur `test-a1b2`). Deux commits de
développement poussés : `4124522` (U4u) et le commit U4v. `validate.py` : 0 erreur avant chaque
commit. Les deux branches jetables sont supprimées ; `main` revenu à 616 entités, 832 instances,
32 archétypes, 90 instances d'événements, 0 erreur. Aucun enrichissement du vault.*

**Bloc 1 — Articles → « et si ? »** (branche `test-a1b1`, article
`articles/fortress_world/20260826_185546_fortress_world_histoire_patrimoine_article_3janvier2098.md`,
choisi avec `cherche_article_test.py` : 10 années seules, 6 incises, pas de Kharg-9).
- **Critère « clé `titre` »** : aucun des 239 articles n'a de clé `titre` (diagnostic du script) ;
  point sans objet. `[contexte article]` affiche le nom du fichier et le paragraphe (14/21).
- **Détection (c, d)** : 8 événements ; 7 passés gardent l'**année seule** (2041 … 2096) ;
  citations propres, sans double guillemet ; ⚠ « date relative » sur « Le 12 décembre dernier » ;
  aucun ⚠ anachronisme (jamais vu, passé en A2).
- **Événement (e, f)** : Projet Mnémosyne 2095 → ✨ Proposer (3 impacts 8 / 7 / 6, U4n),
  simulation (± 0,1 point : variables à 91-96), adoption (portée régionale, intensité modérée),
  liste ④ (Sauter 7 ; « Retiré : rien », normal), injection (`[contexte article]`, U3aa : mots
  ajoutés « clandestin », « reliques » refusés puis corrigés ; 7 faits respectés ; localisation
  `geneve_bunker`), fiche fidèle, ④ « Appliquer » en deux clics (5 fichiers, 0 erreur).
- **Entité depuis la Lecture IA (b)** : « Collectif Mnémosyne — Nœud de Genève » → hypothèse
  (id `collectif_mnemosyne_n_ud_de_geneve` : ligature mal traitée), adoption (étape ① sautée par
  le panneau), injection : entité `collectif_mnemosyne_noeud_de_geneve` créée, **instance en
  échec** (tous champs vides, deux appels) → U4u ; régénérée par `generate_instances.py
  --injection-custom` (après `source ~/.zshrc`) : créée du premier coup, `geneve_bunker`.
- **Signal (a)** : depuis l'article → `patrimonicide_institutionnel_2097` ; « un signal couvre
  toujours les 6 scénarios » (refus de `scenarios: [fortress_world]`) ; texte rendu générique à la
  main ; **enregistré ≠ relu** (nom, forces, durées, polarité de policy_reform) ; simulation des 6
  scénarios (effets < 0,1) ; injection des 4 variables : contrôles U4i (chiffre « 70 » refusé
  deux fois, 3ᵉ essai bon) ; `validate.py` 0 erreur.
- **Entité « comme entité » (b)** : « Exécutif Militaro-Civil du Régime » refusé (existe déjà),
  mais après l'appel IA ; « Musée des Souverainetés Territoriales de Genève-Bunker » : description
  creuse corrigée à la main, `scenarios` réduit à fortress_world, **injection dans les 6
  scénarios** (5 instances + 1 échec `ancrage_reel` recopiant le registre, contrôle légitime) →
  U4v. Cause retrouvée par `git show a4ec83f:et_si/hypotheses.yaml` : `scenarios: fortress_world`
  enregistré en chaîne, et l'entrée d'adoption sans `scenario_hint`.

**Bloc 2 — carte S30** (branche `test-a1b2`).
- Candidats : `scan_candidats_carte.py` (1 219 couples pays / zone).
- **Niger** (`secession_niger_confederation_agadez_2071`, policy_reform) : Lecture IA + Passe
  (124 fiches, 9 lots ; 8 obligatoires vérifiés, 1 confirmé). **Point 4 vu** : rapport ① avec
  « Propositions sans objet, écartées (17) » distinct de « mal formées (20) ». **Point 3 vu** dans
  le GUI : Sauter `2, 9, 99` → ✓ / –, « ⚠ numéro(s) absent(s) de cette liste : 99 », « Retiré de
  l'entrée à l'injection : 1 élément(s) » (fait de zone). Injection (10 faits respectés,
  `agadez`) ; ④ : partage du Niger à la main (tracés), donc pas de relocalisation ; ⑤ : phrase
  obligatoire exacte sans « introuvable mot pour mot » ; les 5 citations « remplacées » étaient
  rétrogradées en possible (cas non atteint → A2).
- **Mali** (`secession_mali_mande_2074`) : 1er tirage, « partition » à une partie écartée ;
  « Nouveau tirage » : `nouvelle_zone republique_federale_du_mande`. Liste ④ : création de zone en
  ⚠ (« proposé par la lecture IA, absent de l'hypothèse ») → Inclure 4 ; Sauter hérité du Niger
  (`2, 9`) corrigé en `2`. Fiche localisée par l'IA à Ségou (`sahel_occidental_dissident`, sous-zone
  « à répartir ») : pas de relocalisation ; mise à la main dans la zone quittée
  (`bloc_souverainiste_non_signataire`, `sed`) → **point 1 vu** : aperçu « → événement …
  relocalisé : bloc_souverainiste_non_signataire → republique_federale_du_mande », puis
  `localisation.zone: republique_federale_du_mande` écrit. **Point 5 vu** : Front Souverainiste
  des Blocs Non-Signataires « disparu » (`annee_fin` 2074, 124 retraits de relations dans 63
  fiches) ; ⑤ « ⏳ Fiches des entités disparues (au passé) : avant / après prêt ». **B4 vu** :
  brouillon de règle de lore `front_souverainiste_des_blocs_non_signataires_disparu_2074`.

**Petits contrôles** (même branche).
- **U4t vu** : rouille du blé 2047 → quatre variables à écart ≤ 3 ramenées à une force (⚠), la
  démographie (10 / 14) garde ses deux forces.
- **U4j vu** : traité de transparence algorithmique 2060 (fortress_world, eco_communalism) :
  polarités +1 / −1 limitées aux deux scénarios.
- **Modifier puis resimuler (U4h) vu** : après Remplacer (date 2060 → 2061), le panneau revient à
  ① avec « ⚠ hypothèse modifiée depuis la simulation : la resimuler » ; adoption acceptée après la
  nouvelle simulation.
- **U4v vu** : « Assemblée des Peuples du Mandé » (policy_reform) → « Instances (1 scénario(s)) »,
  localisée dans `republique_federale_du_mande`.

**U4u** (`patch_u4u_instance_imbriquee.py` ; `instance_generation_common.py`) :
`deballer_instance()` — si la racine de la réponse n'a pas au moins deux champs d'instance, le
sous-objet (3 niveaux au plus, dictionnaire ou liste) qui en porte le plus est utilisé, complété
des autres clés de la racine ; ⚠ « réponse IA imbriquée sous « … » » ; appliqué aussi à la relance
`signes_distinctifs` ; si aucun champ attendu n'est trouvé, la réponse lue est sauvée dans
`gui/logs/llm_json_echec_*.txt` avec la liste de ses clés. Testé sur copie (4 cas) ; diagnostic
non confirmé en réel (la régénération a réussi sans imbrication).

**U4v** (`patch_u4v_scenarios_entite.py` ; `et_si_dossiers.py`, `entree_entite()`) : `scenarios`
en chaîne (un scénario, ou plusieurs séparés par virgules / espaces) lu comme une liste →
`scenario_hint` ; « tous » ou vide : comportement inchangé. 4 tests sur copie, vu en réel.

**Outil** : `cherche_article_test.py` (lecture seule) — articles hors new_sustainability, par
scénario : années seules, incises, Kharg-9 écarté, titre `# …` ou « (sans titre) », diagnostic
des noms de fichiers et des clés d'en-tête.

**Décisions** : A1 clos, règle « pas d'enrichissement avant A1 » levée ; **U4w** (une nouvelle
entité ne couvre par défaut que son scénario de référence ; « Scénarios : » de l'idée imposé) ;
**refonte du panneau « Et si ? »** demandée (B9) ; les défauts trouvés sont listés en B9.

*Enseignement* : les tests de bout en bout ont trouvé deux défauts qui auraient faussé
l'enrichissement (entité étendue aux 6 scénarios, bloc enregistré différent du bloc relu) et
qu'aucun test sur copie n'avait vus. Un mécanisme rare (relocalisation) se teste en plaçant
soi-même la donnée dans le cas voulu, sur branche jetable.

## Clos le 18 décembre 2026 — défauts B9 du 13 déc corrigés (avant l'enrichissement et petits correctifs), U4w → U4ak

*Séance du 18 déc (documents rédigés le 20 déc). Documents du 13 déc déjà commités (`0dd5db0`,
poussé). Quatre patchs, trois commits de développement, tous poussés (`git log origin/main..main`
vide le 20 déc). `validate.py` : 0 erreur avant chaque commit ; vault inchangé (616 entités,
832 instances, 32 archétypes, 90 instances d'événements). Une branche jetable (`test-u4w`) pour le
test d'« Ajouter », supprimée sans commit jetable (le patch, non commité, la suivait :
`git checkout -- et_si/hypotheses.yaml` seul a suffi).*

**U4w + U4x** (`patch_u4w_u4x.py` ; `hypothese_depuis_texte.py`, `app.js`) — points 1 et 2.
- **U4w** : `imposer_scenarios_entite_u4w()` ; ordre : scénarios imposés par l'appelant
  (`--scenarios`), puis ligne « Scénarios : » de l'idée (`scenarios_depuis_idee()`), sinon le seul
  `scenario_ref` ; un scénario imposé hors `scenario_ref` le remplace ; chaque écart en ⚠ avec la
  proposition de l'IA. Prompt d'entité : `scenarios` à null sauf ligne « Scénarios : ». Articles →
  « comme entité » impose `[article.scenario]`. Vu en réel (Musée / Mouvement Commun Midwest :
  `scenarios: [fortress_world]`).
- **U4x** : diagnostic — « Ajouter » écrit la zone de texte telle quelle (aucun appel IA) ; dans
  Articles et Veille, un second clic sur ✨ Proposer / Envoyer remplaçait le bloc corrigé sans
  prévenir (cause la plus probable de l'écart du 13 déc, non prouvée ; aucune « relance U4i » dans
  ces fichiers). Correctif : `ajouter_bloc()` relit l'hypothèse dans le fichier et la compare au
  bloc envoyé (retour arrière si elle diffère), renvoie `bloc_enregistre` ; `afficherBlocEnregistre()`
  l'affiche en cadre vert (Articles, Veille, ✨ Nouvelle hypothèse), zone de texte en lecture
  seule ; second clic à confirmer (`armer2`). Vu en réel sur `test-u4w`.

**U4y → U4ab** (`patch_b9_u4y_u4ab.py` ; `hypothese_depuis_texte.py`, `app.js`) — points 3 à 6.
- **U4y** : `controle_acteurs_propres()` (U4l) appliqué aux signaux, à ✨ Proposer et à Vérifier /
  Ajouter ; consigne ajoutée au prompt. Vu : « Pacte des Forteresses Souveraines » refusé.
- **U4z** : `controle_slugs_u4z()` — tout mot snake_case dans nom, description, contraintes est une
  erreur (tous types).
- **U4aa** : événement d'article — seule la citation reste en contrainte
  (`contraintes_article_u4aa()`), les autres retirées avec ⚠ ; prompt : contraintes vides. Vu :
  3 contraintes (découpage de la citation) retirées.
- **U4ab** : entité d'article — description = texte saisi (`description_entite_article_u4ab()`,
  texte terminé par « Source : article … .md. ») ; « Située dans le scénario » retiré du texte
  envoyé ; U4s et U4z contrôlés dès ✨ Proposer. Vu : description reprise, ⚠ « entité proche :
  mouvement_commun_midwest » (juste).

**Petits correctifs, lot 1** (`patch_b9_petits_1.py` ; `hypothese_depuis_texte.py`,
`et_si_dossiers.py`, `et_si_injecter.py`, `app.js`) — points 7, 8, 9, 12, 15.
- **U4ac** : `et_si_injecter._injecter_entite()` note `instance_stats` dans la décision
  (`noter_injection_entite()`) ; `_statut_entite()` → « injecté partiellement » si des instances sont
  en erreur ; « Annuler la décision » prévient aussi dans ce cas. Les entités injectées avant
  restent « injecté ».
- **U4ad** : `slugifier()` passe par `slugs.slugify` (« Nœud » → `noeud`), repli local avec œ, æ, ß.
- **U4ae** : `nom_en_tete_u4ae()` (texte avant la première virgule, point, deux-points, parenthèse,
  « qui », « dont » ; 2 à 10 mots hors articles) contrôlé par `controle_doublon_entite()` avant
  l'appel IA : refus immédiat si l'entité existe (exacte ou à l'article près).
- **U4af** : « … » ajouté quand un fait retiré est coupé à 100 caractères.
- **U4ag** : `_parcoursActualiser` vide Sauter / Inclure (étapes ③ et ④) quand l'hypothèse change.
  Vu en réel.

**Petits correctifs, lot 2** (`patch_b9_petits_2.py` ; `simuler_et_si.py`, `appliquer_et_si.py`,
`app.js`) — points 13, 14, 16, 17.
- **U4ah** : `_rendre_injection_commune()` — portée « <à choisir> » aussi pour un événement d'un
  seul scénario (hors wild card) ; l'adoption demande alors la portée.
- **U4ai** : cause de la régression — avant la première simulation, le dossier ne connaît pas le
  type (`type_dossier()` → « evenement ») ; le panneau lit d'abord `e.hypothese.type`. Les noms des
  cases (`--consequences-ia`, `--passe-exhaustive`, `--refaire`) étaient bons.
- **U4aj** : `verifier_consequences()` — une « partition » à une seule partie devient
  `nouvelle_zone` (ou `absorber`), correction listée (portion ignorée).
- **U4ak** : `evenement_a_verifier_u4ak()` — événement dans une sous-zone « à répartir » ou sous une
  zone qui porte le pays quitté (et pas dans une sous-zone qui suit) : ⚠ à l'aperçu ④ et case à la
  check-list ⑤ ; jamais déplacé automatiquement.

**Non faits** : points 10 (« nom propre absent »), 11 (« . ». »), 18 (titre dans
`[contexte article]`) — scripts non identifiés. **Non vus en réel** : U4ai (aucun signal non
simulé disponible), U4ac, U4ah, U4aj, U4ak (passés en A2).

*Enseignement* : une « régression » d'affichage peut venir d'une donnée absente au bon moment
(type inconnu avant simulation) plutôt que d'un nom changé ; chercher où la valeur est lue avant
de soupçonner la configuration. Et un test qui n'écrit rien (✨ Proposer sans « Ajouter ») se fait
sans branche jetable.

## Clos le 20 décembre 2026 — B9 points 10, 11, 18 ; refonte du panneau « Et si ? » (R1 → R5b)

*Séance d'une journée. Documents du 18 déc déjà commités (`96305de`). Commits de développement,
tous poussés : `65e8b80` (B9 10/11/18), `b05ebf0` (R1 + R1b), R2, `cddad61` (R3), `d7d6d3d` (R4),
`4ea6b86` (R5a), `9ac4c00` (R5b). `validate.py` : base valide avant les commits (616 entités,
832 instances, 32 archétypes, 90 instances d'événements, 0 erreur). Patchs livrés en `.py` prêts
(aperçu par défaut, `--apply`, `.bak_<tag>`, refus d'un second passage).*

**B9, points restants du 13 déc** (`patch_b9_10_11_18.py`, `inject_custom_events.py`) :
- **10** : faux positif « nom propre absent » (« Genève-Bunker le Projet Mnémosyne ») —
  `_LIEN_U3AA` ne relie plus deux mots à majuscule par un article (le, la, les, l') ni par « et ».
- **11** : `note_coherence` « … Mnémosyne. ». » — point final ajouté seulement si la citation ne
  finit pas déjà par . ! ? ….
- **18** : titre dans `[contexte article]` — `_titre_comme_le_site_b9_18()` (clé `titre` /
  `title`, sinon titre du site par `export_revues.nettoyer_corps`, sinon titre du corps, slug,
  nom de fichier) ; ligne `[contexte article] « titre » — fichier (paragraphe …)`.
Non vus en réel (aucune injection d'article ce jour) : en A2.

**Refonte du panneau « Et si ? »** (demande du 13 déc). Maquette d'abord (artefact Design
« Maquette panneau Et si », https://claude.ai/artifact/23aa1TDdVT5nnnDkwyo5ND : écrans Main,
Signal, Entité, Nouvelle hypothèse, Étape 5). Constat de David : « le Lancer est un peu hors du
circuit, l'utilisateur doit avoir une expérience fluide ». **Décisions** : le nouvel écran
remplace complètement l'entrée « Simulateur » (formulaire générique + Lancer) ; Sauter / Inclure
deviennent des cases à cocher ; lot d'entités par cases dans la liste ; étape ⑤ en liste de
contrôle dans sa carte (option A).
- **R1** (`patch_r1_panneau_etsi.py` ; `et_si_statut.py`, `gui/app.py`, `index.html`, `app.js`) :
  onglet « 🔮 Et si ? » (menu Ajouter au monde), liste groupée (À poursuivre, Fait à la main,
  Terminées, Rejetées) avec recherche et filtres par type ; `et_si_statut.py --tous`, route
  `/api/et_si/liste`. **R1b** : chargement trop long (≈ 10 s : `--lister` 5,2 s + `--dossiers`
  5,0 s) → appels en parallèle, état complet gardé avec la liste (clic immédiat) ; nom lu dans
  la fiche (plus de « · simulé ») ; largeurs fixes et poignées de redimensionnement (liste et
  sortie, mémorisées).
- **R2** : ① Simuler dans sa carte (options payantes selon le type, wild card d'office, signal
  gratuit), flux `/api/run`, colonne Sortie (Résultat, Journal complet, Arrêter). Vu en réel :
  Invasion du Brésil, 1 min 24 s.
- **R3** (`et_si_injecter.py --plan --json`, action `plan` de la route d'injection) : ② ③ ④ dans
  leurs cartes ; ③ en cases à cocher (⚠ décochées, « déjà appliqué » grisé), « Vérifier la liste »,
  « Essai à blanc », « Injecter » ; ④ Aperçu puis Appliquer ; un aperçu ouvre le Journal, une
  action qui écrit relit l'état. Incident : le patch refusé par le Python de l'iMac (« Non-UTF-8
  code starting with '\xc3' ») — ligne de ≈ 15 700 caractères avec accents ; reconstruit avec
  `json.dumps(…, ensure_ascii=True)` (règle pour tout patch à gros bloc de données).
- **R4** (`et_si_statut.py`, route `/api/et_si/clore/<clore|rouvrir|manuel>`) : ⑤ en liste de
  contrôle (rubriques fait / à faire, barre « N sur M », sans objet masquées, case « Marquer cette
  rubrique comme faite » mémorisée dans le navigateur, mêmes actions que l'ancien panneau) ;
  **clôture** `<id>.clos.json` (étape 6, « Rouvrir ») ; ④ sans fichier d'opérations : « Marquer
  comme appliquée à la main ». Vus en réel : Genève appliquée à la main et close ; Piratage
  (0 opération) appliqué, ⑤ 3 rubriques, relecture du lore, rubriques cochées, close.
- **R5a** : volet « Nouvelle hypothèse » au centre (même assistant, `buildAssistantHypothese`
  réutilisé ; événement `etsi:hypotheses` après Ajouter, lot ou Remplacer → liste relue) ;
  « ✏️ Modifier » dans l'en-tête ; ④ sans fichier d'opérations : Aperçu et Appliquer masqués ;
  « Contrôle de la géographie » en deux clics. Vu en réel (volet, Modifier → bloc chargé).
- **R5b** : lot d'entités par cases dans la liste (bandeau « Adopter et injecter », Tout cocher,
  Arrêter après l'entité en cours, bilan dans Résultat) ; entrée « Simulateur (ancien panneau) »
  retirée du menu ; message de suite de la veille ; boutons désactivés du volet grisés. Vu en réel
  (menu, bandeau) ; lot non lancé (payant).

*Enseignement* : une maquette validée avant le code et un patch par séance-étape ont gardé chaque
essai court ; la plupart des corrections sont venues de l'usage réel (lenteur, panneau non
redimensionnable, Genève bloquée à ④), pas des tests sur copie.
