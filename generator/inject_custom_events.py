#!/usr/bin/env python3
"""
inject_custom_events.py — Ourrassol 2098
==========================================

Injecte des "événements custom" (idées fournies par l'utilisateur) dans
le vault, en créant un archétype (evenements/{slug}.md) et une instance
par scénario sélectionné (event_instances/{slug}_{scenario}.md) — même
résultat que create_event.py, mais en mode batch/non-interactif, calqué
sur le pipeline d'inject_custom_signals.py.

PRINCIPE
--------
1. Tu remplis `evenements_custom/queue.yaml` avec une liste d'idées
   d'événements (description, portée, date, intensité...).
2. Tu lances :  python3 inject_custom_events.py
3. Pour chaque idée, le script :
     - sélectionne les variables impactées (si non imposées) et un slug
       d'événement (étape 1, appel API)
     - pour chaque scénario sélectionné : génère l'instance (étape 2,
       appel API), en s'appuyant sur le contexte du scénario, les
       niveaux des variables, le registre des événements (anti-collision
       partagée avec les signaux), et la liste des instances d'entités
       déjà existantes pour ce scénario (pour des acteurs cohérents)
     - valide mécaniquement le résultat (deltas dans une plage
       raisonnable, variables valides, acteurs correspondant à des
       instances réelles, JSON complet) — purement Python
     - si la validation échoue, rappelle le LLM (étape 3, correction
       ciblée) jusqu'à 2 fois
     - injecte l'archétype (1ère fois seulement) + chaque instance
       validée
     - met à jour registre_evenements.md (type=evenement)
     - déplace l'idée de queue.yaml vers processed.yaml
       (ou needs_review.yaml si la validation échoue malgré les retries)

PRÉREQUIS
---------
    pip install anthropic pyyaml --break-system-packages
    export ANTHROPIC_API_KEY=sk-ant-...
    Le registre doit être au format 6 colonnes — lancer
    migrate_registre.py une seule fois avant la première utilisation
    si ce n'est pas déjà fait.

USAGE
-----
    python3 inject_custom_events.py            # traite toute la queue
    python3 inject_custom_events.py --dry-run  # appelle le LLM, valide,
                                                 # affiche le résultat,
                                                 # mais n'écrit rien sur disque
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

from llm_client import call_llm  # tier structured_strict — canonique/référencé

# Réutilisées telles quelles (mêmes chemins REGISTRE_PATH/ETAT_MONDE_PATH,
# même liste SCENARIOS) — ajouté le 12 août 2026, chantier "cohérence
# événements custom / vault, registre, géographie, état du monde". Avant
# ce correctif, inject_custom_events.py ne chargeait jamais
# etat_du_monde_reel.md, contrairement à la génération d'instances
# (create_entities_and_instances.py / generate_instances.py) — un événement
# daté proche d'aujourd'hui pouvait donc être généré sans aucun ancrage sur
# l'actualité réelle.
from instance_generation_common import (
    load_etat_monde_reel, load_scenario_timeline_summary,
    compute_temporal_distribution, format_temporal_summary,
    format_concentration_warnings,
)
from edition_utils import edition_date_to_float, lire_edition_active, MOIS_FR
from echelles import CONVENTION_NIVEAUX, CONSIGNE_IMPACT, texte_echelle, verifier_impact
import dynamique as dyn  # niveaux de persistance (module pur, aucune lecture de fichier)


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

VAULT_ROOT = Path(__file__).resolve().parent.parent  # Ourrassol2098/
VARIABLES_DIR = VAULT_ROOT / "variables"
SCENARIOS_DIR = VAULT_ROOT / "scenarios"
INSTANCES_DIR = VAULT_ROOT / "instances"
EVENEMENTS_DIR = VAULT_ROOT / "evenements"
EVENT_INSTANCES_DIR = VAULT_ROOT / "event_instances"
REGISTRE_PATH = Path(__file__).resolve().parent / "registre_evenements.md"
GEOGRAPHIE_DIR = VAULT_ROOT / "geographie"
EVENEMENTS_CUSTOM_DIR = VAULT_ROOT / "evenements_custom"
QUEUE_PATH = EVENEMENTS_CUSTOM_DIR / "queue.yaml"
PROCESSED_PATH = EVENEMENTS_CUSTOM_DIR / "processed.yaml"
NEEDS_REVIEW_PATH = EVENEMENTS_CUSTOM_DIR / "needs_review.yaml"


MAX_FIX_ATTEMPTS = 2

SCENARIOS = [
    "breakdown",
    "fortress_world",
    "new_sustainability",
    "eco_communalism",
    "policy_reform",
    "reference",
]

VALID_VARS = [
    "systeme_economique_redistribution",
    "gouvernance_institutions",
    "geopolitique_conflits",
    "valeurs_culture_tempo_sociale",
    "organisation_territoires",
    "sante_biotechnologies",
    "frontieres_du_systeme",
    "technologie_information",
    "climat_environnement_global",
    "energie_ressources_critiques",
    "demographie_mobilite_humaine",
    "systemes_productifs_travail",
]

VALID_PORTEES = ["locale", "regionale", "continentale", "globale"]
VALID_INTENSITES = ["faible", "modérée", "forte", "majeure"]
VALID_TYPES_EVENEMENTS = [
    "technological", "systemic", "political_social", "cultural", "environmental",
]

MAX_DELTA_LEVEL = 25  # delta_level absolu maximum jugé raisonnable par variable
WILD_CARD_FORCE_MAX = 35  # U4c : plafond d'une wild card (simuler_et_si.WILD_CARD_FORCE)


# ---------------------------------------------------------------------------
# Lecture des fiches variables / scénarios / instances
# ---------------------------------------------------------------------------

def parse_md(filepath):
    if not filepath.exists():
        return {}, ""
    raw = filepath.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)", raw, re.DOTALL)
    if not m:
        return {}, raw
    fm_str = re.sub(r"\[\[([^\]]+)\]\]", r"\1", m.group(1))
    try:
        fm = yaml.safe_load(fm_str) or {}
    except yaml.YAMLError:
        fm = {}
    return fm, m.group(2).strip()


def build_variables_summary():
    """Résumé condensé des 12 variables pour l'étape 1 (sélection)."""
    chunks = []
    for slug in VALID_VARS:
        fm, _ = parse_md(VARIABLES_DIR / f"{slug}.md")
        domain = ", ".join(fm.get("domain", []) or [])
        chunks.append(f"- {slug} (domain: {domain})")
    return "\n".join(chunks)


def load_scenario_context(scenario):
    fm, body = parse_md(SCENARIOS_DIR / f"{scenario}.md")
    summary = ""
    m = re.search(r"\*\*Résumé\*\*\s*\n(.+?)(?=\n\*\*|\n##|\Z)", body, re.DOTALL)
    if m:
        summary = m.group(1).strip()[:300]
    return {
        "state_of_system": fm.get("state_of_system", ""),
        "trajectory": fm.get("trajectory", ""),
        "tension_level": fm.get("tension_level", ""),
        "political_regime": fm.get("political_regime", ""),
        "transformation_speed": fm.get("transformation_speed", ""),
        "dominant_variables": fm.get("dominant_variables", []) or [],
        "summary": summary,
    }


def load_variables_levels(scenario):
    levels = {}
    for var in VALID_VARS:
        fm, _ = parse_md(VARIABLES_DIR / f"{var}.md")
        states = fm.get("states", {}) or {}
        if scenario in states and isinstance(states[scenario], dict):
            levels[var] = states[scenario].get("level", 50)
    return levels


def load_available_actors(scenario):
    """Liste les instances d'entités existantes pour ce scénario
    (slug, name, role court) — pour que les acteurs choisis par le LLM
    soient cohérents avec le lore déjà établi plutôt qu'inventés."""
    actors = []
    if not INSTANCES_DIR.exists():
        return actors
    for path in sorted(INSTANCES_DIR.glob(f"*_{scenario}.md")):
        fm, _ = parse_md(path)
        slug = fm.get("slug", path.stem)
        name = fm.get("name", slug)
        role = str(fm.get("role_dans_scenario", "")).strip()
        role_short = re.sub(r"\s+", " ", role)[:120]
        actors.append({"slug": slug, "name": name, "role": role_short})
    return actors


# ---------------------------------------------------------------------------
# Registre des événements (partagé avec inject_custom_signals.py)
# ---------------------------------------------------------------------------

def read_registre_text():
    if not REGISTRE_PATH.exists():
        return ""
    return REGISTRE_PATH.read_text(encoding="utf-8")


def _est_ligne_separateur(ligne: str) -> bool:
    """
    Détecte une ligne séparatrice de tableau markdown (`|---|---|` ou une
    variante espacée/alignée comme `| --------- | --------- |`, produite
    par certains éditeurs -- Obsidian notamment -- qui réalignent les
    colonnes automatiquement).

    Portée le 7 août 2026 depuis inject_custom_signals.py (audit point
    1.2 du backlog), où elle avait déjà été écrite le 26 juillet 2026 pour
    corriger le même bug ici -- jamais répercutée dans ce fichier jusqu'à
    ce que fix_annee_debut_placeholder.py révèle indépendamment le même
    symptôme : `line.startswith("|---")` ne matchait QUE le format
    compact, donc parse_registre_table() retournait 0 ligne pour la
    section "## breakdown" du registre réel (reformatée avec des espaces),
    rendant get_registre_excerpt_for_variables()/get_all_evenements()
    aveugles sur tout ce scénario -- anti-collision d'événements
    inopérante spécifiquement sur breakdown, sans erreur levée.
    """
    contenu = ligne.strip()
    if not contenu.startswith("|"):
        return False
    interieur = contenu.replace("|", "")
    return bool(interieur.strip()) and all(c in "-: \t" for c in interieur)


def parse_registre_table(scen_body):
    rows = []
    table_started = False
    for line in scen_body.split("\n"):
        if _est_ligne_separateur(line):
            table_started = True
            continue
        if table_started and line.startswith("|"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            rows.append(cols)
        elif table_started and not line.startswith("|"):
            break
    return rows


def get_registre_excerpt_for_variables(registre_text, variables, scenario):
    """Filtre le registre aux lignes concernant les variables données,
    pour le scénario en cours — anti-collision ciblée pour l'étape 2."""
    lines_out = []
    parts = re.split(r"\n## (" + "|".join(SCENARIOS) + r")\n", registre_text)
    for i in range(1, len(parts), 2):
        scen = parts[i]
        if scen != scenario:
            continue
        body = parts[i + 1]
        for cols in parse_registre_table(body):
            if len(cols) < 6:
                continue
            row_vars = [v.strip() for v in cols[3].split(",")]
            if any(v in row_vars for v in variables):
                lines_out.append("| " + " | ".join(cols) + " |")
    return "\n".join(lines_out)


def get_all_evenements(registre_text):
    events = set()
    parts = re.split(r"\n## (" + "|".join(SCENARIOS) + r")\n", registre_text)
    for i in range(1, len(parts), 2):
        body = parts[i + 1]
        for cols in parse_registre_table(body):
            if len(cols) >= 6:
                events.add(cols[5].strip().lower())
    return events


def regenerate_registre_with_event(scenario, event_slug, variables, date, evenement_cle):
    """Ajoute une ligne type=evenement au registre pour ce scénario."""
    registre_text = read_registre_text()
    parts = re.split(r"(\n## (?:" + "|".join(SCENARIOS) + r")\n)", registre_text)
    output = [parts[0]]

    for i in range(1, len(parts), 2):
        header = parts[i]
        body = parts[i + 1]
        scen = header.strip().replace("## ", "")

        lines = body.split("\n")
        table_start = None
        for idx, l in enumerate(lines):
            stripped = l.strip()
            is_separator = (
                stripped.startswith('|---')
                or stripped.startswith('| ---')
                or (stripped.startswith('|') and '---' in stripped and stripped.replace('|','').replace('-','').replace(' ','').replace(':','') == '')
            )
            if is_separator:
                table_start = idx
                break

        if table_start is None:
            # Pas de table trouvée pour ce scénario — on ne peut pas injecter
            raise ValueError(f"Pas de table trouvée dans le registre pour le scénario {scen!r}")

        rows = []
        end_idx = len(lines)
        for idx in range(table_start + 1, len(lines)):
            l = lines[idx]
            if not l.startswith("|"):
                end_idx = idx
                break
            cols = [c.strip() for c in l.strip("|").split("|")]
            rows.append(cols)

        if scen == scenario:
            rows.append([
                "evenement", str(date), event_slug, ", ".join(variables),
                "—", evenement_cle,
            ])

        def date_key(row):
            try:
                return int(row[1].split("-")[0])
            except Exception:
                return 9999

        rows.sort(key=date_key)

        new_table_lines = ["| " + " | ".join(r) + " |" for r in rows]
        new_body_lines = lines[: table_start + 1] + new_table_lines + lines[end_idx:]
        output.append(header)
        output.append("\n".join(new_body_lines))

    new_content = "".join(output)

    all_rows = []
    parts2 = re.split(r"\n## (" + "|".join(SCENARIOS) + r")\n", new_content)
    for i in range(1, len(parts2), 2):
        all_rows.extend(parse_registre_table(parts2[i + 1]))

    signal_rows = sum(1 for r in all_rows if len(r) >= 1 and r[0] == "signal")
    evenement_rows = sum(1 for r in all_rows if len(r) >= 1 and r[0] == "evenement")
    unique_signals = signal_rows // len(SCENARIOS)

    new_content = re.sub(
        r"Total : \d+ entrées \(\d+ signaux uniques × 6 scénarios( \+ \d+ entrées d'événements custom)?\)\.",
        "Total : {} entrées ({} signaux uniques × 6 scénarios + {} entrées d'événements custom).".format(
            signal_rows + evenement_rows, unique_signals, evenement_rows
        ),
        new_content,
    )
    REGISTRE_PATH.write_text(new_content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Appels LLM
# ---------------------------------------------------------------------------

def get_client():
    """Conservé pour compatibilité — retourne None, call_claude_json n'en a plus besoin."""
    return None


def call_claude_json(client, system, user_content, max_tokens=3000):
    text = call_llm(
        system_prompt=system,
        user_prompt=user_content,
        max_tokens=max_tokens,
        temperature=0.0,
        task_tier="structured_strict",
    ).strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    # Extraire le premier objet JSON valide (robustesse si le LLM ajoute du texte après)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Tentative via raw_decode : extrait le premier objet JSON et ignore le reste
        try:
            obj, _ = json.JSONDecoder().raw_decode(text)
            return obj
        except json.JSONDecodeError:
            # Dernier recours : chercher le premier {...} complet
            m = re.search(r"(\{.*\})", text, re.DOTALL)
            if m:
                return json.loads(m.group(1))
            raise


def step1_select_variables_and_type(client, idea, variables_hint, variables_hint_count):
    summary = build_variables_summary()

    hints = variables_hint or []
    hints = [h for h in hints if h in VALID_VARS]
    max_vars = variables_hint_count if variables_hint_count else 2
    max_vars = max(1, min(4, max_vars))

    hint_txt = ""
    if hints:
        hint_txt = (
            f"\nL'utilisateur impose déjà ces variables comme impactées : "
            f"{', '.join(hints)}. Tu DOIS les inclure. Tu peux en ajouter "
            f"d'autres si pertinent, dans la limite du plafond ci-dessous.\n"
        )

    user_content = f"""Voici une idée d'événement à intégrer dans le simulateur de
presse fictive Ourrassol 2098 :

DESCRIPTION :
{idea['description']}

PORTÉE : {idea['portee']}
DATE APPROXIMATIVE : {idea['date_approximative']}
INTENSITÉ : {idea['intensite']}
{hint_txt}
Voici les 12 variables systémiques du système (avec leur domaine) :
{summary}

TÂCHE :
1. Choisis entre 1 et {max_vars} variables impactées par cet événement
   (privilégie 2 par défaut, plus si l'événement est clairement structurant).
2. Détermine le type d'événement parmi : {", ".join(VALID_TYPES_EVENEMENTS)}.
Réponds UNIQUEMENT en JSON, sans aucun texte autour, format exact :
{{"variables": ["slug1"], "type_evenement": "political_social"}}
"""
    return call_claude_json(client, "Tu es un assistant de world-building.", user_content)


def step2_develop_instance(client, idea, event_slug, type_evenement, variables,
                            scenario, registre_excerpt, available_actors,
                            actors_hint, previous=None, issues=None,
                            zone_hint=None):
    sc_ctx = load_scenario_context(scenario)
    var_levels = load_variables_levels(scenario)

    vars_ctx = CONVENTION_NIVEAUX + "\n" + "\n".join(
        f"- {v} : level {var_levels.get(v, '?')}/100 ({texte_echelle(v) or 'échelle non définie'})"
        for v in variables
    )

    actors_hint_txt = ""
    if actors_hint:
        actors_hint_txt = (
            f"\nL'utilisateur impose ces acteurs : {', '.join(actors_hint)}. "
            f"Tu DOIS les inclure si leur slug correspond à une instance "
            f"listée ci-dessous.\n"
        )

    zone_hint_txt = ""
    if zone_hint:
        zone_hint_txt = (
            f"\nAncrage géographique souhaité par l'utilisateur : **{zone_hint}**. "
            f"Utilise cette zone comme contexte géographique principal de l'événement "
            f"dans ce scénario.\n"
        )

    # date_precise (chantier "Suite narrative des événements", 6 septembre 2026) :
    # présent uniquement quand l'idée vient du bouton "Promouvoir en événement"
    # de l'onglet Articles -- porte la date réelle et complète de l'article
    # source (jour/mois/année), contrairement à date_approximative qui ne porte
    # qu'une année. Ne remplace PAS la règle générale de dérive +/- 10 ans (cas
    # général : idée d'actu sans source précise) -- vient s'y ajouter avec un
    # discernement explicite, car deux cas totalement différents se cachent
    # derrière un article source : soit il rapporte un événement contemporain
    # à sa date de publication (ancrage serré souhaitable), soit il est
    # rétrospectif (anniversaire, référence historique -- l'événement réel est
    # bien plus ancien que l'article qui en parle, forcer un ancrage sur la
    # date de l'article serait alors faux). Voir cas réel du 6 septembre :
    # article du 2 août 2098 célébrant un lancement de... 2047.
    #
    # Version resserrée (6 septembre, après échec du 1er essai réel) : la
    # première formulation autorisait la dérive +/- 10 ans dans LES DEUX cas,
    # ce qui donnait au LLM une échappatoire facile pour ignorer l'ancrage
    # serré voulu pour le cas 1 -- observé en conditions réelles sur le cas
    # Milwaukee-Basse (article du 3 janvier, LLM parti sur le 12 juillet malgré
    # la consigne). La dérive +/- 10 ans est maintenant réservée au SEUL cas 2
    # (rétrospectif), et le cas 1 est formulé en "DOIT" sans échappatoire,
    # cohérent avec le ton des autres règles dures de ce même bloc.
    date_rule_txt = "- La date peut varier de +/- 10 ans par rapport à la date approximative"
    if idea.get("date_precise"):
        date_rule_txt = (
            f"- Cet événement est proposé à partir d'un article existant, daté du "
            f"{idea['date_precise']}. Détermine d'abord lequel des deux cas "
            f"suivants s'applique, à partir du contenu de la description "
            f"ci-dessus :\n"
            f"  (1) L'article décrit un événement CONTEMPORAIN à sa date de "
            f"publication (un fait qui vient de se produire) : la date de "
            f"l'événement DOIT alors rester dans la MÊME SAISON que "
            f"{idea['date_precise']} -- pas de dérive de plusieurs mois, encore "
            f"moins vers la saison opposée. Aucune exception dans ce cas.\n"
            f"  (2) L'article est RÉTROSPECTIF (anniversaire, référence "
            f"historique -- l'événement d'origine est clairement antérieur à "
            f"l'article) : dans ce cas SEULEMENT, ignore la date de l'article "
            f"et ancre-toi sur la période suggérée par le récit lui-même, qui "
            f"peut être bien antérieure (dérive de +/- 10 ans ou plus par "
            f"rapport à la date approximative si le récit le justifie).\n"
            f"  CONTRAINTE SYSTÈME (les deux cas) : la date de l'événement ne "
            f"doit jamais dépasser l'année 2098 -- l'année finale de la fiction "
            f"dans son ensemble."
        )

    # PATCH_S27_INJECTION_IMPOSEE : date fixée et valeurs imposées
    impositions_txt = _texte_impositions(idea, scenario)
    faits_txt = _texte_faits(idea, scenario)  # PATCH_S27_V818
    contexte_txt = _texte_contexte_article(idea, scenario)  # U3s
    if contexte_txt:   # U3t : sobriété quand un passage d'article est fourni
        contexte_txt += ("Ne prête à un personnage de l'article que des paroles qui figurent dans ce passage ; "
                         "n'ajoute aucune citation entre guillemets, aucune date plus précise (jour, mois, saison) "
                         "que celle du passage, aucun chiffre, lieu ni détail de scène qui n'y figure pas.\n")
        desc_consigne_txt = ("description journalistique de l'événement — 3-4 lignes sobres sur l'événement "
                             "choisi seul, à sa date : ni scène, ni dialogue, ni détail absent du passage, "
                             "sans recopier le passage")   # U3y
        contexte_txt += ("N'écris jamais le nom d'un scénario (ex. « new_sustainability ») dans la description "
                         "ni dans les conséquences. Les conséquences se limitent à des tensions ou des tendances que "
                         "le passage permet de déduire : aucun débat, aucune réaction d'autorité ou de médias, aucun "
                         "chiffre qui n'est pas dans le passage.\n")   # U3w
        an_ev_u3y = _annee_evenement_u3y(idea)
        if an_ev_u3y:   # U3y
            contexte_txt += (f"L'événement choisi date de {an_ev_u3y}, alors que le passage peut décrire une époque "
                             f"plus tardive. La description et la réalisation racontent UNIQUEMENT cet événement, tel "
                             f"qu'il se produit en {an_ev_u3y} : ne recopie pas le passage, n'y mets aucun fait "
                             f"postérieur à {an_ev_u3y} ni « aujourd'hui ». date_label : l'année seule si le passage "
                             f"ne donne ni mois ni saison.\n")
    else:
        desc_consigne_txt = "description journalistique de l'événement — 3-4 lignes vivantes"
    if idea.get("date_imposee") is not None and impositions_txt:
        date_rule_txt = (f"- La date est FIXÉE à {int(float(idea['date_imposee']))} "
                         f"(issue d'une simulation) : n'en propose pas d'autre")

    actors_list_txt = "\n".join(
        f"  - {a['slug']} ({a['name']}) : {a['role']}" for a in available_actors
    ) or "  (aucune instance d'entité disponible pour ce scénario)"

    if previous is None:
        task = """TÂCHE : génère l'instance de cet événement pour ce scénario,
au format JSON demandé ci-dessous."""
    else:
        issues_txt = "\n".join(f"- {i}" for i in issues)
        task = f"""L'instance précédente a échoué la validation mécanique :
{issues_txt}

Voici l'instance précédente :
{json.dumps(previous, ensure_ascii=False, indent=2)}

TÂCHE : corrige UNIQUEMENT les points listés ci-dessus, en gardant le
reste identique autant que possible."""

    user_content = f"""Tu génères l'instance d'un événement custom pour le projet
Ourrassol 2098, dans le scénario "{scenario}".

## ÉVÉNEMENT
- Slug : {event_slug}
- Type : {type_evenement}
- Portée : {idea['portee']}
- Date approximative : {idea['date_approximative']}
- Intensité : {idea['intensite']}
- Description originale : {idea['description']}
{actors_hint_txt}{zone_hint_txt}{impositions_txt}{faits_txt}{contexte_txt}
## SCÉNARIO {scenario.upper()}
- État : {sc_ctx['state_of_system']} | Tension : {sc_ctx['tension_level']}/5 | Trajectoire : {sc_ctx['trajectory']}
- Régime : {sc_ctx['political_regime']} | Vitesse : {sc_ctx['transformation_speed']}
- Variables dominantes : {", ".join(sc_ctx['dominant_variables'][:4])}
- Contexte : {sc_ctx['summary']}

## NIVEAUX DES VARIABLES IMPACTÉES
{vars_ctx}

## ACTEURS DISPONIBLES (instances d'entités existantes pour ce scénario)
Choisis en priorité parmi ceux-ci pour les acteurs impliqués — n'en
invente un nouveau (texte libre) que si vraiment aucun ne convient :
{actors_list_txt}

## EXTRAIT DU REGISTRE DES ÉVÉNEMENTS (anti-collision, ce scénario, ces variables)
{registre_excerpt or "(aucune entrée existante pour ces variables dans ce scénario)"}

## CHRONOLOGIE RÉELLE DU SCÉNARIO {scenario.upper()} (jalons datés majeurs/structurants)
{load_scenario_timeline_summary(scenario)}

## ÉTAT DU MONDE RÉEL (référence factuelle, PAS de la fiction)
{load_etat_monde_reel()}

## CONSIGNE

Règles importantes :
- L'événement DOIT être cohérent avec l'état du monde — si le scénario est
  en effondrement, l'événement reflète cet effondrement (peut ne pas se
  produire, se produire différemment, ou avoir des conséquences opposées
  à l'intention originale)
- L'événement DOIT aussi rester cohérent avec la CHRONOLOGIE RÉELLE DU
  SCÉNARIO ci-dessus (ne pas contredire un jalon déjà établi à une date
  proche) et, si sa date est proche d'aujourd'hui, avec l'ÉTAT DU MONDE
  RÉEL ci-dessus — une escalade proche dans le temps doit s'ancrer sur
  une tension réellement documentée, pas être inventée hors-sol
- Le nom peut être identique, une variante, ou radicalement différent
{date_rule_txt}
- Les impacts sur les variables doivent être cohérents avec leurs levels
  actuels et leur échelle (pas d'impact qui pousserait une variable déjà
  proche de 0 ou de 100 au-delà de ses bornes), et chaque delta_level doit
  rester entre 0 et {MAX_DELTA_LEVEL}
- {CONSIGNE_IMPACT}
- Le champ "evenement_cle" doit être une phrase courte (4-11 mots) contenant
  une année à 4 chiffres (n'importe où dans la phrase — début, milieu ou
  fin), sans collision avec le registre fourni ci-dessus
- Si l'événement est impossible ou absurde dans ce scénario, le dire
  clairement (impossible_dans_scenario: true) et proposer une variante
  plausible quand même

{task}

Réponds UNIQUEMENT en JSON, sans aucun texte autour, format exact :
{{
  "nom": "Nom de l'événement dans ce scénario",
  "date": 2055,
  "date_label": "description de la date ex: printemps 2055",
  "evenement_cle": "phrase courte 4-11 mots avec une année 2055 (n'importe où dans la phrase)",
  "realisation": "comment l'événement se réalise (ou ne se réalise pas) dans ce monde — 3-5 lignes",
  "description_complete": "{desc_consigne_txt}",
  "consequences": "conséquences à long terme dans ce monde — 2-3 lignes",
  "acteurs": ["slug_instance_existante_ou_texte_libre"],
  "impact_sur_variables": [
    {{"variable": "slug_variable", "delta_level": 15, "duree": 20, "polarite": 1}}
  ],
  "propagation_via_matrice": true,
  "impossible_dans_scenario": false,
  "note_coherence": "pourquoi c'est cohérent avec ce monde — 1 ligne"
}}
"""
    return call_claude_json(client, "Tu es un assistant de world-building.", user_content, max_tokens=2500)


# ---------------------------------------------------------------------------
# Validation mécanique
# ---------------------------------------------------------------------------

def truncate_actors(instance_data, actors_hint, actors_hint_count, available_actors):
    """Filtre dur sur le nombre d'acteurs, même principe que la troncature
    déjà appliquée aux variables dans process_idea() — la consigne du
    prompt ("choisis entre 1 et {n} acteurs") n'est qu'indicative, le LLM
    peut la dépasser. Les hints imposés par l'utilisateur sont toujours
    préservés en priorité, même logique que pour variables_hint_count.
    Ajouté le 14 août 2026 (backlog P15 — acteurs_hint_count était calculé
    et borné [1-4] mais jamais réellement appliqué : ni transmis à
    step2_develop_instance(), ni utilisé par validate_instance(), la
    valeur était calculée puis jetée sans effet sur le nombre d'acteurs
    réellement produit par le LLM)."""
    acteurs = instance_data.get("acteurs") or []
    if len(acteurs) <= actors_hint_count:
        return
    valid_actor_slugs = {a["slug"] for a in available_actors}
    hints_valid = [h for h in (actors_hint or []) if h in valid_actor_slugs]
    kept = list(dict.fromkeys(hints_valid + acteurs))[:actors_hint_count]
    print(f"  ⚠ {len(acteurs)} acteur(s) reçu(s) au lieu de {actors_hint_count} max "
          f"— troncature (hints préservés).")
    instance_data["acteurs"] = kept


def validate_instance(instance_data, variables, scenario, registre_text, available_actors,
                      max_delta=MAX_DELTA_LEVEL):   # U4c
    issues = []

    required = ["nom", "date", "evenement_cle", "realisation",
                "description_complete", "consequences"]
    for field in required:
        if not instance_data.get(field):
            issues.append(f"Champ requis manquant ou vide : '{field}'")

    evenement_cle = str(instance_data.get("evenement_cle", ""))
    wc = len(evenement_cle.split())
    if evenement_cle and (wc < 4 or wc > 11):
        issues.append(f"'evenement_cle' a {wc} mots (attendu 4-11) : {evenement_cle!r}")

    year_match = re.search(r"\b(\d{4})\b", evenement_cle)
    if evenement_cle and not year_match:
        issues.append(f"'evenement_cle' sans année (4 chiffres) : {evenement_cle!r}")

    all_events = get_all_evenements(registre_text)
    if evenement_cle.strip().lower() in all_events:
        issues.append(f"'evenement_cle' déjà présent dans le registre : {evenement_cle!r}")

    impacts = instance_data.get("impact_sur_variables") or []
    if not isinstance(impacts, list):
        issues.append("'impact_sur_variables' doit être une liste")
        impacts = []

    impacted_vars = set()
    for imp in impacts:
        if not isinstance(imp, dict):
            issues.append(f"Entrée impact_sur_variables invalide : {imp!r}")
            continue
        var = imp.get("variable", "")
        if var not in VALID_VARS:
            issues.append(f"Variable inconnue dans impact_sur_variables : {var!r}")
            continue
        impacted_vars.add(var)
        delta = imp.get("delta_level")
        if delta is None:
            delta = 0
        try:
            delta = float(delta)
        except (TypeError, ValueError):
            issues.append(f"[{var}] delta_level non numérique : {imp.get('delta_level')!r}")
            continue
        if abs(delta) > max_delta:   # U4c
            issues.append(
                f"[{var}] delta_level={delta} hors plage raisonnable "
                f"(0 à {max_delta})"
            )
        # Convention de signe (27 septembre 2026, echelles.py)
        issues.extend(verifier_impact(delta, imp.get("polarite", 1), prefixe=f"[{var}] "))

    missing_vars = set(variables) - impacted_vars
    if missing_vars and not instance_data.get("impossible_dans_scenario"):
        issues.append(
            f"Variables annoncées mais non impactées : {sorted(missing_vars)}"
        )

    valid_actor_slugs = {a["slug"] for a in available_actors}
    acteurs = instance_data.get("acteurs") or []
    for a in acteurs:
        if a not in valid_actor_slugs:
            # Pas bloquant : texte libre accepté, mais signalé pour info
            # si ça ressemble à un slug (snake_case) sans correspondre à
            # une instance réelle -> probable wikilink cassé.
            if re.fullmatch(r"[a-z0-9_]+", a) and a not in valid_actor_slugs:
                issues.append(
                    f"Acteur '{a}' ressemble à un slug d'instance mais ne "
                    f"correspond à aucune instance existante pour {scenario} "
                    f"— utiliser un slug de la liste fournie ou un texte libre"
                )

    return issues


# ---------------------------------------------------------------------------
# Injection — écriture des fichiers
# ---------------------------------------------------------------------------

def yaml_scalar(value):
    """Sérialise une valeur scalaire YAML en s'assurant que les valeurs
    contenant ':' ou d'autres caractères spéciaux sont correctement quotées."""
    dumped = yaml.dump(value, allow_unicode=True, default_flow_style=True).strip()
    # yaml.dump ajoute \n à la fin et des quotes si nécessaire
    if dumped.endswith("\n..."):
        dumped = dumped[:-3].strip()
    return dumped


def write_archetype_file(event_slug, idea, type_evenement, variables, scenarios, display_name=None):
    EVENEMENTS_DIR.mkdir(parents=True, exist_ok=True)

    vars_yaml = "\n".join(f"  - {v}" for v in variables)
    scenarios_yaml = "\n".join(f"  - {s}" for s in scenarios)

    instance_rows = ""
    for sc in SCENARIOS:
        if sc in scenarios:
            instance_rows += f"| [[{sc}]] | [[{event_slug}_{sc}]] | | |\n"
        else:
            instance_rows += f"| [[{sc}]] | — | — | — |\n"

    name = display_name or event_slug.replace("_", " ").capitalize()

    content = f"""---
name: {name}
type: event_archetype
slug: {event_slug}
type_evenement: {type_evenement}
portee: {idea['portee']}
date_approximative: {idea['date_approximative']}
intensite: {idea['intensite']}
persistance: {idea.get('persistance') or dyn.PERSISTANCE_DEFAUT}
description: >
  {idea['description'].strip()}
variables_hint:
{vars_yaml}
scenarios_instances:
{scenarios_yaml}
date_creation: {datetime.now().strftime("%Y-%m-%d")}
custom_source: {idea.get('source', 'actualite')}
---

# {name}

## Description archétypale
{idea['description'].strip()}

## Instances par scénario
| Scénario | Instance | Réalisation | Impact |
|---|---|---|---|
{instance_rows}
"""
    path = EVENEMENTS_DIR / f"{event_slug}.md"
    path.write_text(content, encoding="utf-8")
    return path


def write_instance_file(event_slug, type_evenement, idea, scenario, instance_data):
    EVENT_INSTANCES_DIR.mkdir(parents=True, exist_ok=True)
    slug_instance = f"{event_slug}_{scenario}"

    def yaml_list(lst, n=2):
        if not lst:
            return ""
        pad = "  " * n
        return "\n" + "\n".join(f"{pad}- {i}" for i in lst)

    impacts_yaml = ""
    for imp in (instance_data.get("impact_sur_variables") or []):
        if not isinstance(imp, dict):
            continue
        var = imp.get("variable", "")
        if var not in VALID_VARS:
            continue
        impacts_yaml += "\n  - variable: {}\n    delta_level: {}\n    duree: {}\n    polarite: {}".format(
            var, imp.get("delta_level") or 0, imp.get("duree") or 20, imp.get("polarite") or 1,
        )

    acteurs_yaml = yaml_list(instance_data.get("acteurs", []))
    impossible = instance_data.get("impossible_dans_scenario", False)

    vars_md = "\n".join(
        "- **{}** : delta {:+} sur {} ans".format(
            imp.get("variable", "?"),
            abs(imp.get("delta_level") or 0) * (imp.get("polarite") or 1),
            imp.get("duree") or 20,
        )
        for imp in (instance_data.get("impact_sur_variables") or [])
        if isinstance(imp, dict) and imp.get("variable") in VALID_VARS
    ) or "_aucun_"

    acteurs_md = "\n".join(
        f"- [[{a}]]" for a in (instance_data.get("acteurs") or [])
    ) or "_aucun_"

    content = """---
name: {nom}
type: event_instance
slug: {slug_instance}""".format(
        nom=yaml_scalar(instance_data.get("nom", event_slug)),
        slug_instance=slug_instance,
    ) + """
archetype: {event_slug}
scenario: {scenario}
type_evenement: {type_evenement}
portee: {portee}
date: {date}
date_label: {date_label}
impossible: {impossible}
custom: true
description: >
  {desc}
consequences: >
  {consequences}
realisation: >
  {realisation}
impact_sur_variables:{impacts_yaml}
propagation:
  via_matrice: {via_matrice}
persistance: {persistance}{mode_ligne}
acteurs_impliques:{acteurs_yaml}
note_coherence: {note}
custom_source: {source}
date_creation: {date_creation}
developpements: []
---

# {nom_md}

## Réalisation dans [[{scenario}]]
{realisation}

## Description journalistique
{desc}

## Conséquences
{consequences}

## Impact sur les variables
{vars_md}

## Acteurs impliqués
{acteurs_md}

## Note de cohérence
{note_md}
""".format(
        event_slug=event_slug,
        scenario=scenario,
        type_evenement=type_evenement,
        portee=idea["portee"],
        date=instance_data.get("date", idea["date_approximative"]),
        date_label=instance_data.get("date_label", str(idea["date_approximative"])),
        impossible=str(impossible).lower(),
        desc=instance_data.get("description_complete", "").replace("\n", " "),
        consequences=instance_data.get("consequences", "").replace("\n", " "),
        realisation=instance_data.get("realisation", "").replace("\n", " "),
        impacts_yaml=impacts_yaml,
        via_matrice=str(instance_data.get("propagation_via_matrice", True)).lower(),
        # Persistance du choc chiffré (27 septembre 2026) : lue par
        # loader.load_event_instances_for_scenario() puis dynamique.py.
        # Modifiable à la main dans chaque instance (une par scénario).
        persistance=idea.get("persistance") or dyn.PERSISTANCE_DEFAUT,
        # PATCH_S19_CHAINE : `mode: rupture` (lu par loader.py) seulement si imposé.
        mode_ligne=("\nmode: rupture" if instance_data.get("mode") == "rupture" else "")
        + ("\nwild_card: true" if instance_data.get("wild_card") else ""),   # U4c
        acteurs_yaml=acteurs_yaml,
        note=yaml_scalar(instance_data.get("note_coherence") or ""),
        note_md=" ".join(str(instance_data.get("note_coherence") or "").split()),   # U3l : texte brut pour le corps
        source=idea.get("source", "actualite"),
        date_creation=datetime.now().strftime("%Y-%m-%d"),
        vars_md=vars_md,
        acteurs_md=acteurs_md,
        nom_md=instance_data.get("nom", event_slug),
    )

    path = EVENT_INSTANCES_DIR / f"{slug_instance}.md"
    path.write_text(content, encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Gestion de la queue
# ---------------------------------------------------------------------------

def load_yaml_list(path, key="queue"):
    if not path.exists():
        return []
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data.get(key, []) or []


def save_yaml_list(path, items, key="queue"):
    EVENEMENTS_CUSTOM_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.dump({key: items}, allow_unicode=True, sort_keys=False),
                     encoding="utf-8")


def append_yaml_list(path, item, key="processed"):
    items = load_yaml_list(path, key=key)
    items.append(item)
    save_yaml_list(path, items, key=key)


QUEUE_TEMPLATE = """\
# evenements_custom/queue.yaml
#
# Ajoute ici tes idées d'événements custom (observations de l'actualité,
# idées narratives...). Lance ensuite :
#
#   python3 generator/inject_custom_events.py            ← injection réelle
#   python3 generator/inject_custom_events.py --dry-run  ← test sans écriture
#
# CHAMPS :
#   id                    : identifiant court lisible (lettres, chiffres, underscores)
#   description           : l'idée en langage naturel, quelques phrases suffisent
#   portee                : locale | regionale | continentale | globale
#   date_approximative     : année 2025-2098 (peut varier de +/-10 ans par scénario ;
#                            2098 = année finale de la fiction, borne mise à jour le
#                            6 septembre 2026, voir clamp_date_dans_plage())
#   intensite              : faible | modérée | forte | majeure
#                            (la FORCE de l'événement, oriente le delta_level)
#   persistance            : optionnel. ephemere | normale | durable | permanente
#                            (la DURÉE de l'effet chiffré après sa montée :
#                            demi-vie 10 ans / défaut du type / 40 ans / aucune
#                            décroissance -- valeurs réglables dans dynamique.py,
#                            table PERSISTANCE). Absent = normale. Modifiable
#                            après coup dans chaque event_instances/*.md.
#   scenarios             : liste de scénarios à couvrir, ou null pour les 6 par défaut
#                            (valeurs : breakdown, fortress_world, new_sustainability,
#                            eco_communalism, policy_reform, reference)
#   variables_hint         : optionnel. null si tu ne sais pas — le LLM choisit
#                            automatiquement. Sinon une variable (chaîne) ou
#                            plusieurs (liste) que tu IMPOSES comme impactées.
#                            Variables disponibles :
#                              systeme_economique_redistribution | gouvernance_institutions
#                              geopolitique_conflits | valeurs_culture_tempo_sociale
#                              organisation_territoires | sante_biotechnologies
#                              frontieres_du_systeme | technologie_information
#                              climat_environnement_global | energie_ressources_critiques
#                              demographie_mobilite_humaine | systemes_productifs_travail
#   variables_hint_count   : optionnel, entier 1-4. Plafond du nombre total de
#                            variables (hint(s) inclus). Défaut : 2.
#   acteurs_hint           : optionnel. null si tu ne sais pas — le LLM choisit
#                            parmi les instances d'entités existantes pour
#                            chaque scénario. Sinon un slug d'instance (chaîne)
#                            ou plusieurs (liste) que tu IMPOSES. Un slug
#                            suffixé _<scénario> ne vaut que pour ce scénario.
#   acteurs_hint_count     : optionnel, entier 1-4. Plafond du nombre total
#                            d'acteurs (hint(s) inclus). Défaut : 2.
#   zone_hint              : optionnel. null si tu ne sais pas — le LLM choisit
#                            librement l'ancrage géographique. Sinon une zone
#                            (chaîne libre, ex: "Bassin du Congo") que tu IMPOSES
#                            comme lieu d'ancrage de l'événement — injectée
#                            directement dans le prompt de génération.
#   source                 : libre — date, lien d'article...
#   edition_active          : optionnel, true/false. Défaut false. Si true,
#                            la date/date_label proposée par le LLM est
#                            écrasée par l'édition active (state/editions.json)
#                            -- pour capturer un sujet de l'édition en cours,
#                            où le mois est déjà connu avec certitude
#                            (contrairement à date_approximative, purement
#                            indicative pour le worldbuilding historique).
#                            Avertit sans bloquer si aucune édition active.
#
#   impacts_imposes        : optionnel (simulateur « et si ? »). Forces IMPOSÉES
#                            par scénario, l'IA ne les recalcule pas :
#                              fortress_world:
#                                - {variable: geopolitique_conflits,
#                                   delta_level: 20, duree: 5, polarite: 1}
#                            Mêmes variables dans chaque scénario ; scenarios
#                            null = les scénarios listés ici.
#   date_imposee           : optionnel, année 2025-2098 imposée (prime sur
#                            edition_active).
#   via_matrice_impose     : optionnel, true/false imposé.
#   faits_imposes          : optionnel (simulateur, v8.18). Faits que le récit ne
#                            doit pas contredire, par scénario :
#                              breakdown:
#                                - {fait: "X disparaît en 2076", slug: x_breakdown,
#                                   sort: disparait}
#                            (sort : disparait | change | reste | zone | contrainte ;
#                            « reste » déclenche un ⚠ si le texte détruit l'entité).
# EXEMPLE :
#   - id: guerre_israelo_iranienne
#     description: >
#       Conflit armé direct entre Israël et l'Iran, frappes sur les
#       infrastructures nucléaires et pétrolières, risque d'escalade
#       régionale impliquant les puissances du Golfe.
#     portee: globale
#     date_approximative: 2026
#     intensite: majeure
#     persistance: normale
#     scenarios: null
#     variables_hint: [geopolitique_conflits, energie_ressources_critiques]
#     variables_hint_count: null
#     acteurs_hint: null
#     acteurs_hint_count: null
#     zone_hint: null
#     source: actualite_2026-06
#
# Les idées traitées sont déplacées vers processed.yaml (succès) ou
# needs_review.yaml (échec après corrections automatiques).
# ──────────────────────────────────────────────────────────────────────────────

queue:
"""


def save_queue_with_template(remaining):
    EVENEMENTS_CUSTOM_DIR.mkdir(parents=True, exist_ok=True)
    if remaining:
        items_yaml = yaml.dump(remaining, allow_unicode=True,
                               sort_keys=False, default_flow_style=False)
        indented = "\n".join("  " + line for line in items_yaml.splitlines())
        content = QUEUE_TEMPLATE + indented + "\n"
    else:
        content = QUEUE_TEMPLATE + "  [] # ← remplace [] par tes idées\n"
    QUEUE_PATH.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Boucle principale
# ---------------------------------------------------------------------------

def apply_edition_active_date(instance_data, idea_id):
    """
    Écrase date/date_label par la date de l'édition active (2 septembre
    2026, chantier "Éditions datées", point 4). Déclenché par
    `edition_active: true` sur l'idée dans queue.yaml -- pour le cas
    précis "je capture un sujet de l'édition en cours", où le mois est
    déjà connu avec certitude, plutôt que de laisser le LLM deviner
    (son prompt l'autorise explicitement à dévier de +/- 10 ans de la
    date approximative fournie -- adapté au worldbuilding historique,
    pas à une capture précise du mois en cours).

    Ne bloque jamais : si aucune édition n'est active (state/editions.json
    absent/vide), avertit et laisse la date proposée par le LLM inchangée
    -- cohérent avec le repli déjà appliqué ailleurs (generate.py).
    """
    edition_active = lire_edition_active()
    if not edition_active:
        print(f"  ⚠ [{idea_id}] edition_active demandé mais aucune édition "
              f"active dans state/editions.json -- date du LLM conservée.")
        return
    annee, mois = edition_active["annee"], edition_active["mois"]
    instance_data["date"] = edition_date_to_float(annee, mois)
    instance_data["date_label"] = "{} {}".format(MOIS_FR[mois], annee)
    print(f"  -> date forcée sur l'édition active : {instance_data['date']} "
          f"({instance_data['date_label']})")


def clamp_date_dans_plage(instance_data):
    """
    Garde-fou final (6 septembre 2026, 2e itération -- voir
    validate.py::validate_events() pour l'historique complet de la
    correction). validate.py impose qu'une date d'événement custom reste
    dans [2025, 2098] : 2098 est l'année FINALE de la fiction dans son
    ensemble (pas un "présent" mobile à exclure -- 1ère itération de la
    journée, abandonnée après clarification de David : les articles
    peuvent être préparés à l'avance et datés au-delà de l'édition
    actuellement active, plusieurs éditions successives couvrant
    différents mois de cette même année 2098). Borne fixe, ne dépend pas
    de l'édition active.

    Découvert via 3 vraies violations produites le jour même (validate.py,
    section EVENTS, alors sur l'ancienne borne [2025-2097]) -- toutes
    trois des événements créés via l'action "Promouvoir en événement"
    (onglet Articles) sur des articles datés 2098.

    Ne modifie rien si la date est déjà valide. Sinon, ramène l'année à
    la borne la plus proche et ajuste date_label en conséquence (simple
    remplacement du fragment d'année, la saison/le mois du label restent
    inchangés). Reste utile même avec la borne à 2098 : protège contre
    une dérive du LLM au-delà de cette année finale (rare mais possible
    si l'année de l'article source approche ou dépasse déjà 2098).
    """
    date = instance_data.get("date")
    if date is None:
        return
    try:
        annee = int(date)
    except (TypeError, ValueError):
        return

    ANNEE_MAX_EVENEMENT = 2098
    if 2025 <= annee <= ANNEE_MAX_EVENEMENT:
        return

    annee_clampee = max(2025, min(ANNEE_MAX_EVENEMENT, annee))
    # Préserve la fraction éventuelle (dates au format année.mois, voir
    # edition_date_to_float()) en ne remplaçant que la partie entière.
    fraction = date - annee if isinstance(date, float) else 0
    instance_data["date"] = annee_clampee + fraction

    ancien_label = instance_data.get("date_label", "") or ""
    nouveau_label = ancien_label.replace(str(annee), str(annee_clampee)) if str(annee) in ancien_label else str(annee_clampee)
    instance_data["date_label"] = nouveau_label

    print(f"  ⚠ Date {annee} hors plage [2025-{ANNEE_MAX_EVENEMENT}] (validate.py) -- "
          f"ramenée à {annee_clampee} ('{nouveau_label}')")


# PATCH_S27_INJECTION_IMPOSEE (11 octobre 2026) -- forces, date et propagation
# imposées par le simulateur « et si ? ». Sans ces champs dans l'idée, rien ne change.

def lire_impositions(idea):
    """Lit et contrôle impacts_imposes / date_imposee / via_matrice_impose.
    Retourne (impositions ou None, erreurs). Les valeurs ne sont jamais
    corrigées en silence : une valeur invalide est une erreur."""
    brut = idea.get("impacts_imposes")
    date = idea.get("date_imposee")
    via = idea.get("via_matrice_impose")
    mode = idea.get("mode_impose")   # PATCH_S19_CHAINE : choc | rupture
    wild = idea.get("wild_card_impose") is True   # U4c
    plafond = WILD_CARD_FORCE_MAX if wild else MAX_DELTA_LEVEL
    if brut is None and date is None and via is None and mode is None:
        return None, []
    erreurs, impacts = [], {}
    if brut is not None:
        if not isinstance(brut, dict) or not brut:
            erreurs.append("impacts_imposes doit être un dictionnaire {scénario: [impacts]}")
            brut = {}
        for sc, liste in brut.items():
            if sc not in SCENARIOS:
                erreurs.append(f"impacts_imposes : scénario inconnu {sc!r}")
                continue
            if not isinstance(liste, list) or not liste:
                erreurs.append(f"impacts_imposes[{sc}] doit être une liste non vide")
                continue
            propres = []
            for n, imp in enumerate(liste, 1):
                ou = f"impacts_imposes[{sc}] n°{n}"
                if not isinstance(imp, dict):
                    erreurs.append(f"{ou} mal formé")
                    continue
                var = str(imp.get("variable") or "").strip()
                if var not in VALID_VARS:
                    erreurs.append(f"{ou} : variable inconnue {var!r}")
                    continue
                try:
                    force = abs(float(imp.get("delta_level")))
                except (TypeError, ValueError):
                    erreurs.append(f"{ou} : delta_level absent ou non numérique")
                    continue
                if not 1 <= force <= plafond:   # U4c
                    erreurs.append(f"{ou} : delta_level {force:g} hors de 1-{plafond}")
                    continue
                try:
                    pol = int(imp.get("polarite"))
                except (TypeError, ValueError):
                    pol = None
                if pol not in (1, -1):
                    erreurs.append(f"{ou} : polarite doit valoir 1 ou -1")
                    continue
                try:
                    duree = float(imp.get("duree") or 10)
                except (TypeError, ValueError):
                    erreurs.append(f"{ou} : duree non numérique")
                    continue
                if duree <= 0:
                    erreurs.append(f"{ou} : duree doit être positive")
                    continue
                propres.append({"variable": var,
                                "delta_level": int(force) if force == int(force) else force,
                                "duree": int(duree) if duree == int(duree) else duree,
                                "polarite": pol})
            if propres:
                impacts[sc] = propres
        jeux = {tuple(sorted(i["variable"] for i in v)) for v in impacts.values()}
        if len(jeux) > 1:
            erreurs.append("impacts_imposes : les scénarios doivent porter les mêmes variables")
    if date is not None:
        try:
            date = float(date)
        except (TypeError, ValueError):
            erreurs.append("date_imposee non numérique")
            date = None
        if date is not None and not 2025 <= date <= 2098.12:   # U3e : 2098.12 = décembre 2098
            erreurs.append(f"date_imposee {date:g} hors de 2025-2098")
    if via is not None and not isinstance(via, bool):
        erreurs.append("via_matrice_impose doit valoir true ou false")
    if mode is not None:
        mode = str(mode).strip().lower()
        if mode not in ("choc", "rupture"):
            erreurs.append(f"mode_impose {idea.get('mode_impose')!r} inconnu (choc | rupture)")
        elif mode == "rupture" and not impacts:
            erreurs.append("mode_impose: rupture sans impacts_imposes (la rupture a besoin de ses forces)")
    if wild and mode != "rupture":   # U4c
        erreurs.append("wild_card_impose sans mode_impose: rupture (une wild card est une rupture)")
    if erreurs:
        return None, erreurs
    return {"impacts": impacts, "date": date, "via_matrice": via, "mode": mode, "wild_card": wild}, []


def appliquer_impositions(instance_data, idea, scenario):
    """Remplace dans la réponse de l'IA ce que l'idée impose (appelé après chaque
    réponse, essai initial et relances, AVANT la validation)."""
    imp, _ = lire_impositions(idea)
    if not imp:
        return
    if scenario in imp["impacts"]:
        instance_data["impact_sur_variables"] = [dict(i) for i in imp["impacts"][scenario]]
    if imp["date"] is not None:
        annee = int(imp["date"])
        instance_data["date"] = int(imp["date"]) if imp["date"] == annee else imp["date"]
        label = str(instance_data.get("date_label") or "")
        ancienne = re.search(r"\b(20\d\d)\b", label)
        if ancienne and ancienne.group(1) != str(annee):
            label = label.replace(ancienne.group(1), str(annee))
        elif not ancienne:
            label = str(annee)
        instance_data["date_label"] = label
    if imp["via_matrice"] is not None:
        instance_data["propagation_via_matrice"] = imp["via_matrice"]
    if imp.get("mode"):
        instance_data["mode"] = imp["mode"]   # PATCH_S19_CHAINE, écrit par write_instance_file()
    if imp.get("wild_card"):   # U4c, écrit par write_instance_file()
        instance_data["wild_card"] = True
    if instance_data.get("impossible_dans_scenario"):
        print(f"  ⚠ [{scenario}] l'IA juge l'événement impossible dans ce scénario, "
              f"mais les impacts sont imposés : relire la fiche.")


def _texte_impositions(idea, scenario):
    """Bloc du prompt de l'étape 2 : ce qui est fixé, pour que le texte raconte ce choc-là."""
    imp, _ = lire_impositions(idea)
    if not imp:
        return ""
    lignes = ["", "## VALEURS IMPOSÉES (issues d'une simulation, NE PAS LES MODIFIER)"]
    for i in imp["impacts"].get(scenario, []):
        sens = "aggrave" if i["polarite"] > 0 else "apaise"
        lignes.append(f"- {i['variable']} : force {i['delta_level']}, {sens}, montée sur {i['duree']} ans")
    if imp["date"] is not None:
        lignes.append(f"- Date de l'événement : {int(imp['date'])}")
    if imp["via_matrice"] is not None:
        # PATCH_S27_V818 : ne plus donner le mot « matrice » à l'IA (il finissait dans le récit).
        lignes.append(f"- Effet propagé aux autres variables : {'oui' if imp['via_matrice'] else 'non'} "
                      f"(mécanique interne du simulateur : ne nomme jamais ce mécanisme ni le mot "
                      f"« matrice » dans le récit)")
    if imp.get("mode") == "rupture":   # PATCH_S19_CHAINE
        lignes.append("- Nature : RUPTURE DURABLE -- l'événement change pour de bon l'équilibre du monde ; "
                      "ses effets ne s'estompent pas avec le temps (ce n'est pas un choc passager)")
    if imp.get("wild_card"):   # U4c
        lignes.append("- WILD CARD : événement improbable voulu par l'auteur. Il SE PRODUIT dans ce scénario "
                      "(impossible_dans_scenario : false), même s'il va contre la logique du monde : raconte-le "
                      "pleinement, sans l'atténuer pour le rendre vraisemblable")
    lignes.append("Écris la réalisation, la description et les conséquences pour qu'elles "
                  "correspondent à ces valeurs (ampleur, sens et date).")
    return "\n".join(lignes) + "\n"


# PATCH_S27_V818 (13 octobre 2026) -- faits imposés par le simulateur « et si ? »
# (sort des acteurs du récit, contraintes de l'hypothèse). Sans faits_imposes, rien ne change.

def _faits_du_scenario(idea, scenario):
    """faits_imposes : {scénario: [fait]} ou [fait] (tous scénarios) ; un fait est une
    phrase ou {fait, slug, sort}. Retourne une liste de dicts."""
    brut = idea.get("faits_imposes")
    if isinstance(brut, dict):
        liste = brut.get(scenario) or []
    elif isinstance(brut, list):
        liste = brut
    else:
        return []
    out = []
    for f in liste if isinstance(liste, list) else []:
        if isinstance(f, str) and f.strip():
            out.append({"fait": f.strip()})
        elif isinstance(f, dict) and str(f.get("fait") or "").strip():
            out.append(f)
    return out


def _texte_faits(idea, scenario):
    faits = _faits_du_scenario(idea, scenario)
    if not faits:
        return ""
    return ("\n## FAITS IMPOSÉS (issus de la simulation -- le récit ne doit JAMAIS les contredire)\n"
            + "\n".join(f"- {f['fait']}" for f in faits)
            + "\nSi la description originale semble contredire un de ces faits, les faits priment.\n")


# U3s (11 novembre 2026) -- contexte de l'article d'origine pour l'étape 2
_DERNIER_ARTICLE_U3S = {}   # U3t : scénario -> texte de l'article trouvé (pour le contrôle des citations)
_ARTICLE_INFO_U3AA = {}   # U3aa : scénario -> {fichier, citation}


def _fait_de_article_u3w(fait, scenario):
    """U3w : le fait imposé est-il une phrase (8 mots au moins) de l'article d'origine ?"""
    article = _DERNIER_ARTICLE_U3S.get(scenario)
    if not article:
        return False
    n = _norm_ctx_u3s(fait)
    return len(n.split()) >= 8 and n in _norm_ctx_u3s(article)


def _noms_scenario_u3w(instance_data):
    """U3w : [(champ, scénario)] pour chaque nom de scénario écrit dans la description ou les
    conséquences (la réalisation est exclue)."""
    out = []
    for k in ("description_complete", "consequences"):
        t = str(instance_data.get(k) or "")
        for s in SCENARIOS:
            if re.search(r"(?<![a-z_])" + re.escape(s) + r"(?![a-z_])", t):
                out.append((k, s))
    return out


def _annee_evenement_u3y(idea, instance_data=None):
    """U3y : année de l'événement (date imposée, sinon date de la fiche), ou None."""
    for v in (idea.get("date_imposee"), (instance_data or {}).get("date")):
        try:
            a = int(float(v))
        except (TypeError, ValueError):
            continue
        if 2025 <= a <= 2098:
            return a
    return None


def _anachronismes_u3y(instance_data, idea, scenario):
    """U3y : années postérieures à l'événement, ou « aujourd'hui », dans la réalisation ou la
    description d'un événement tiré d'un article. Liste de messages (vide sinon)."""
    if not _DERNIER_ARTICLE_U3S.get(scenario):
        return []
    an = _annee_evenement_u3y(idea, instance_data)
    if not an:
        return []
    out = []
    for k in ("realisation", "description_complete"):
        t = str(instance_data.get(k) or "")
        apres = sorted({int(a) for a in re.findall(r"(?<!\d)(20\d\d)(?!\d)", t) if an < int(a) <= 2098})
        if apres:
            out.append(f"{k} cite des années postérieures à l'événement ({an}) : "
                       + ", ".join(str(a) for a in apres))
        if an < 2097 and re.search(r"aujourd.hui", t, re.IGNORECASE):
            out.append(f"{k} parle d'« aujourd'hui » pour un événement de {an}")
    return out


def _citations_absentes_u3t(instance_data, scenario):
    """U3t : citations « … » (4 mots au moins) du récit absentes de l'article d'origine."""
    article = _DERNIER_ARTICLE_U3S.get(scenario)
    if not article:
        return []
    base = _norm_ctx_u3s(article)
    out = []
    for k in ("realisation", "description_complete", "consequences"):
        for m in re.finditer(r"«\s*([^»]{15,}?)\s*»", str(instance_data.get(k) or "")):
            q = _norm_ctx_u3s(m.group(1))
            if len(q.split()) >= 4 and q not in base:
                out.append(" ".join(m.group(1).split())[:140])
    return out


def _norm_ctx_u3s(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s or "").lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s).split())


def _titre_comme_le_site_b9_18(corps):
    """B9-18 : titre de l'article lu comme sur le site (export_revues.nettoyer_corps) ; "" sinon."""
    try:
        from export_revues import nettoyer_corps
        titre, _ = nettoyer_corps(corps, "")
        return " ".join(str(titre or "").replace("*", "").split())
    except (Exception, SystemExit):  # noqa: BLE001 -- le titre est un plus, jamais un blocage
        return ""


def _texte_contexte_article(idea, scenario, max_chars=2800):
    """Bloc du prompt : paragraphe de l'article d'où vient la citation imposée (U3i), avec ses
    voisins. Vide si aucune citation d'au moins 8 mots, ou si elle n'est pas trouvée dans UN
    SEUL article de articles/<scénario>/. Ne lève jamais d'exception."""
    _DERNIER_ARTICLE_U3S.pop(scenario, None)   # U3t
    _ARTICLE_INFO_U3AA.pop(scenario, None)   # U3aa
    try:
        cands = [f["fait"] for f in _faits_du_scenario(idea, scenario)
                 if (f.get("sort") or "contrainte") == "contrainte"
                 and len(_norm_ctx_u3s(f["fait"]).split()) >= 8]
        dossier = VAULT_ROOT / "articles" / scenario
        if not cands or not dossier.is_dir():
            return ""
        for cand in cands:
            cible = _norm_ctx_u3s(cand)
            trouves = []
            for f in sorted(dossier.glob("*.md")):
                brut = f.read_text(encoding="utf-8", errors="ignore")
                m = re.match(r"^---\n(.*?)\n---\n?(.*)", brut, re.DOTALL)
                fm_txt, corps = (m.group(1), m.group(2)) if m else ("", brut)
                paras = [p.strip() for p in re.split(r"\n\s*\n", corps)
                     if p.strip() and not re.fullmatch(r"[-*_\s]{3,}", p.strip())]   # U4p
                for i, p in enumerate(paras):
                    if cible in _norm_ctx_u3s(p):
                        trouves.append((f, fm_txt, paras, i))
                        break
            if len(trouves) != 1:
                continue
            f, fm_txt, paras, i = trouves[0]
            try:
                fm = yaml.safe_load(fm_txt) or {}
            except yaml.YAMLError:
                fm = {}
            titre_corps = next((re.sub(r"^#+\s*|^\*\*|\*\*$", "", p.splitlines()[0]).strip()   # U4p
                                for p in paras if re.match(r"^(#+\s|\*\*.+\*\*$)", p.splitlines()[0])), "")
            titre = str((fm.get("titre") or fm.get("title") if isinstance(fm, dict) else "")
                        or _titre_comme_le_site_b9_18("\n\n".join(paras)) or titre_corps   # B9-18
                        or (str(fm.get("slug") or "").replace("_", " ") if isinstance(fm, dict) else "")
                        or f.stem)
            passage = "\n\n".join(paras[max(0, i - 1): i + 2]).replace("*", "")
            if len(passage) > max_chars:
                passage = passage[:max_chars].rsplit(" ", 1)[0] + " […]"
            _DERNIER_ARTICLE_U3S[scenario] = " ".join(paras)   # U3t
            _ARTICLE_INFO_U3AA[scenario] = {"fichier": f.name, "citation": cand}   # U3aa
            print(f"  [contexte article] « {titre} » — {f.name} (paragraphe {i + 1}/{len(paras)})")   # B9-18
            return (f"\n## CONTEXTE DE L'ARTICLE D'ORIGINE (« {titre} »)\n{passage}\n"
                    "Ce passage est la SOURCE de l'événement : reprends les acteurs, lieux, chiffres et "
                    "rattachements tels qu'ils y figurent. N'invente AUCUNE réaction d'autorité, aucun débat, "
                    "consortium, acteur ni sigle qui n'est pas dans ce passage. Pour les conséquences, reste "
                    "sur des tensions ou des tendances plausibles, sans les présenter comme des faits déjà "
                    "survenus.\n")
        return ""
    except Exception:  # noqa: BLE001 -- le contexte est un plus, jamais un blocage
        return ""


def _plie_v818(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s or "").lower())
    return "".join(c for c in s if not unicodedata.combining(c))


MOTS_DESTRUCTION_V818 = re.compile(
    r"detrui|\brase|\braye|aneanti|dispar|n'existe plus|effondr|en cendres|englouti|raye de la carte")


def verifier_faits(instance_data, idea, scenario, available_actors):
    """Avertissements (jamais bloquants) : entité censée survivre associée à une
    destruction dans une même phrase ; mot « matrice » dans le récit."""
    avert = []
    textes = " ".join(str(instance_data.get(k) or "")
                      for k in ("realisation", "description_complete", "consequences"))
    if re.search(r"\bmatrices?\b", _plie_v818(textes)):
        avert.append("le récit emploie « matrice » (terme interne du simulateur) : à retoucher")
    noms = {a["slug"]: a["name"] for a in available_actors}
    phrases = re.split(r"(?<=[.!?])\s+", textes)
    for f in _faits_du_scenario(idea, scenario):
        if f.get("sort") != "reste" or not f.get("slug"):
            continue
        nom = str(noms.get(f["slug"]) or f["slug"])
        morceaux = [_plie_v818(m.strip()) for m in re.split(r"\s+[—–-]\s+", nom) if len(m.strip()) >= 6]
        for ph in phrases:
            pp = _plie_v818(ph)
            if any(m in pp for m in morceaux) and MOTS_DESTRUCTION_V818.search(pp):
                avert.append(f"{nom} ({f['slug']}) doit survivre, mais une phrase l'associe à une "
                             f"destruction : « {' '.join(ph.split())[:160]} »")
                break
    return avert


# PATCH_S30_CONTRAINTES (31 octobre 2026) : les faits imposés « contrainte », « change » et
# « zone » sont vérifiés par l'IA (verifier_faits ne regarde que « reste »).
SORTS_CONTROLES_S30 = ("contrainte", "change", "zone")


def verifier_contraintes(instance_data, idea, scenario):
    """Faits imposés non respectés par le récit : liste de phrases (vide si tout est
    respecté, s'il n'y a pas de fait à contrôler, ou si l'appel échoue — alors ⚠)."""
    faits = [f for f in _faits_du_scenario(idea, scenario)
             if (f.get("sort") or "contrainte") in SORTS_CONTROLES_S30]
    if FICHE_DEPUIS_ARTICLE_U3AA and str(idea.get("description") or "").strip():   # U3ac
        # le texte est celui de l'hypothèse (U3aa) : le fait tiré de l'article n'est plus à contrôler
        faits = [f for f in faits if not _fait_de_article_u3w(f["fait"], scenario)]
    if not faits:
        return []
    recit = "\n\n".join(f"{k} : {' '.join(str(instance_data.get(k)).split())}"
                        for k in ("nom", "evenement_cle", "realisation", "description_complete", "consequences")
                        if instance_data.get(k))
    liste = "\n".join(f"{i}. " + ("[ARTICLE] " if _fait_de_article_u3w(f['fait'], scenario) else "")
                      + f['fait'] for i, f in enumerate(faits, 1))   # U3w
    system = ("Tu contrôles la cohérence d'un récit d'événement fictif avec des faits imposés. "
              "Tu réponds uniquement en JSON.")
    user = f"""FAITS IMPOSÉS :
{liste}

RÉCIT :
{recit}

Pour chaque fait, dis si le récit le respecte.
- NON respecté : le récit le contredit, ou met autre chose à sa place (autre rattachement, autre pays,
  autre institution, sens d'évolution inverse : un acteur censé décliner qui gagne du pouvoir, etc.).
- Respecté : le récit le confirme, ou n'en parle pas — sauf si le fait est le sujet même de
  l'événement : il doit alors y figurer.
- Un fait marqué [ARTICLE] vient de l'article d'origine : le récit doit en reprendre les éléments
  essentiels (qui, quoi, quand, issue : libération, démenti, bilan…) ; l'omission d'un de ces
  éléments, ou une version qui en change le sens, = NON respecté.
Ne juge que les faits listés, ni le style ni la vraisemblance.
Réponds : {{"faits": [{{"n": 1, "respecte": true, "citation": "", "explication": ""}}]}}
- citation : passage exact du récit qui contredit le fait (vide si respecté) ;
- explication : une phrase."""
    try:
        rep = call_claude_json(None, system, user, max_tokens=1200)
    except Exception as e:
        print(f"  ⚠ [{scenario}] vérification des faits imposés impossible ({type(e).__name__}) : "
              "relire le récit à la main")
        return []
    out = []
    for r in (rep.get("faits") if isinstance(rep, dict) else None) or []:
        if not isinstance(r, dict) or str(r.get("respecte")).strip().lower() not in ("false", "non", "0"):
            continue
        try:
            f = faits[int(r.get("n")) - 1]
        except (TypeError, ValueError, IndexError):
            continue
        cit = " ".join(str(r.get("citation") or "").split())[:200]
        expl = " ".join(str(r.get("explication") or "").split())
        out.append(f"« {f['fait']} »" + (f" — {expl}" if expl else "") + (f" (récit : « {cit} »)" if cit else ""))
    print(f"  [faits imposés] {len(faits)} contrôlé(s), {len(out)} non respecté(s)")
    return out


# U3aa (14 novembre 2026) -- fiche d'un événement d'article : textes repris, jamais générés.
# Quand l'article ne donne qu'une phrase, tout texte écrit par l'IA autour est de l'invention
# (constat du 11 nov. sur 4 fiches). Sans passage d'article retrouvé, rien ne change.
FICHE_DEPUIS_ARTICLE_U3AA = True
CONSEQUENCES_ARTICLE_U3AA = "L'article d'origine ne précise pas de conséquences de cet événement."
_VAULT_NOMS_U3AA = {}   # cache : scénario -> liste de noms normalisés (entourés d'espaces)

_CAP_U3AA = r"[A-ZÀ-ÖØ-Þ][\w'’-]*"
_LIEN_U3AA = r"(?:\s+(?:de|du|des|pour|sur|au|aux|en)\s+|\s+d['’]\s*|\s+)"   # B9-10 : ni article ni « et »
_SEQ_NOMS_U3AA = re.compile(_CAP_U3AA + "(?:" + _LIEN_U3AA + _CAP_U3AA + ")*")
_DEBUTS_U3AA = {"le", "la", "les", "l", "un", "une", "des", "dans", "en", "ce", "cet", "cette", "ces",
                "depuis", "aujourd", "pour", "sur", "avec", "mais", "et", "ainsi", "alors", "puis",
                "il", "elle", "ils", "elles", "son", "sa", "ses", "leur", "leurs", "au", "aux", "du"}


def _noms_propres_u3aa(texte):
    """Séquences de mots capitalisés (noms propres, sigles). Un mot capitalisé isolé en
    début de phrase n'est pas retenu ; un article ou une préposition en tête est retiré."""
    out = []
    for phrase in re.split(r"(?<=[.!?])\s+", str(texte or "")):
        for m in _SEQ_NOMS_U3AA.finditer(phrase):
            mots = m.group(0).split()
            if m.start() == 0:
                while mots and re.sub(r"['’].*$", "", mots[0]).lower() in _DEBUTS_U3AA:
                    mots = mots[1:]
                if len(mots) < 2 and (m.start() == 0 and len(m.group(0).split()) <= 1 or not mots):
                    continue
                if len(mots) == 1 and not mots[0].isupper():
                    continue
            if mots:
                out.append(" ".join(mots))
    return out


def _noms_vault_u3aa(scenario):
    """Noms (normalisés, entourés d'espaces) des instances du scénario, des entités et des zones."""
    if scenario in _VAULT_NOMS_U3AA:
        return _VAULT_NOMS_U3AA[scenario]
    noms = set()
    try:
        for a in load_available_actors(scenario):
            noms.add(" " + _norm_ctx_u3s(a.get("name")) + " ")
        d = VAULT_ROOT / "entites"
        if d.is_dir():
            for p in d.glob("*.md"):
                fm, _ = parse_md(p)
                if fm.get("name"):
                    noms.add(" " + _norm_ctx_u3s(fm["name"]) + " ")
        for z in load_all_zones_event(scenario).values():
            for k in ("nom", "name"):
                if z.get(k):
                    noms.add(" " + _norm_ctx_u3s(z[k]) + " ")
    except Exception:  # noqa: BLE001 -- contrôle d'information, jamais un blocage
        pass
    noms.discard("  ")
    _VAULT_NOMS_U3AA[scenario] = noms
    return noms


def appliquer_fiche_article_u3aa(instance_data, idea, scenario):
    """U3aa : remplace les textes écrits par l'IA par ceux de l'article (voir l'en-tête du patch).
    Appelé après chaque réponse de l'IA (essai initial et relances), avant la validation."""
    if not FICHE_DEPUIS_ARTICLE_U3AA:
        return
    article = _DERNIER_ARTICLE_U3S.get(scenario)
    desc = " ".join(str(idea.get("description") or "").split())
    if not article or not desc:
        return
    info = _ARTICLE_INFO_U3AA.get(scenario) or {}
    instance_data["realisation"] = desc
    instance_data["description_complete"] = desc
    instance_data["consequences"] = CONSEQUENCES_ARTICLE_U3AA
    cit = " ".join(str(info.get("citation") or "").split())
    instance_data["note_coherence"] = (
        "Événement tiré de l'article d'origine" + (f" ({info['fichier']})" if info.get("fichier") else "")
        + ((f" : « {cit} »" + ("" if re.search(r"[.!?…]$", cit) else ".")) if cit else ".")   # B9-11
        + " Textes repris de l'hypothèse, sans ajout."
    )
    try:
        an = int(float(instance_data.get("date")))
    except (TypeError, ValueError):
        an = None
    if an:
        label = str(instance_data.get("date_label") or "")
        base = set(_norm_ctx_u3s(article).split())
        mots = [w for w in _norm_ctx_u3s(re.sub(r"\d+", " ", label)).split() if len(w) >= 3]
        if not label or any(w not in base for w in mots):
            instance_data["date_label"] = str(an)
    print(f"  [fiche article] {scenario} : textes repris de l'hypothèse et de l'article (U3aa)")


def _noms_absents_u3aa(instance_data, scenario):
    """U3aa : noms propres / sigles du texte absents de l'article ET du vault. Liste (vide sinon)."""
    article = _DERNIER_ARTICLE_U3S.get(scenario)
    if not article:
        return []
    base = " " + _norm_ctx_u3s(article) + " "
    vault = _noms_vault_u3aa(scenario)
    vus, out = set(), []
    for k in ("realisation", "description_complete", "consequences"):
        for c in _noms_propres_u3aa(instance_data.get(k)):
            n = _norm_ctx_u3s(c)
            if not n or n in vus:
                continue
            vus.add(n)
            if (" " + n + " ") in base or any((" " + n + " ") in v for v in vault):
                continue
            out.append(c)
    return out


# U3ab (14 novembre 2026) -- nom / evenement_cle d'un événement d'article : mots de l'hypothèse.
def _mots_titres_u3ab(instance_data, idea, scenario):
    """Mots (4 lettres ou plus) de nom / evenement_cle absents de la description de l'hypothèse.
    Liste de « champ : mot » ; vide sans article retrouvé ou sans description."""
    if not _DERNIER_ARTICLE_U3S.get(scenario):
        return []
    desc = _norm_ctx_u3s(idea.get("description"))
    if not desc:
        return []
    racines = {w[:5] for w in desc.split() if len(w) >= 4}
    out = []
    for champ in ("nom", "evenement_cle"):
        for w in _norm_ctx_u3s(instance_data.get(champ)).split():
            if len(w) >= 4 and not w.isdigit() and w[:5] not in racines and f"{champ} : {w}" not in out:
                out.append(f"{champ} : {w}")
    return out


def _issues_titres_u3ab(instance_data, idea, scenario):
    mots = _mots_titres_u3ab(instance_data, idea, scenario)
    if not mots:
        return []
    desc = " ".join(str(idea.get("description") or "").split())
    return ["'nom' et 'evenement_cle' doivent reprendre les mots de la description de l'hypothèse, "
            f"sans rien y ajouter (mots absents : {', '.join(mots)}). Description : « {desc} »"]


def process_idea(client, idea, dry_run=False):
    idea_id = idea.get("id", "sans_id")
    variables_hint = idea.get("variables_hint")
    if isinstance(variables_hint, str):
        variables_hint = [variables_hint]
    variables_hint_count = idea.get("variables_hint_count")

    actors_hint = idea.get("acteurs_hint")
    if isinstance(actors_hint, str):
        actors_hint = [actors_hint]
    actors_hint_count = idea.get("acteurs_hint_count") or 2
    actors_hint_count = max(1, min(4, actors_hint_count))

    zone_hint = idea.get("zone_hint") or None

    # Persistance du choc chiffré (27 septembre 2026) -- vérifiée AVANT tout
    # appel LLM, puis normalisée dans une COPIE de l'idée (l'idée d'origine
    # reste telle quelle dans processed.yaml/needs_review.yaml).
    persistance = dyn.normaliser_persistance(idea.get("persistance")) or dyn.PERSISTANCE_DEFAUT
    if persistance not in dyn.PERSISTANCE:
        return {"status": "needs_review", "idea": idea,
                "reason": "persistance {!r} inconnue (valeurs : {})".format(
                    idea.get("persistance"), ", ".join(dyn.PERSISTANCE))}
    idea = {**idea, "persistance": persistance}

    scenarios = idea.get("scenarios") or list(SCENARIOS)
    scenarios = [s for s in scenarios if s in SCENARIOS]

    # PATCH_S27_INJECTION_IMPOSEE : contrôle des valeurs imposées AVANT tout appel IA.
    impositions, err_imp = lire_impositions(idea)
    if err_imp:
        return {"status": "needs_review", "idea": idea,
                "reason": "valeurs imposées invalides : " + " ; ".join(err_imp)}
    if impositions and impositions["impacts"]:
        if not idea.get("scenarios"):
            scenarios = [s for s in SCENARIOS if s in impositions["impacts"]]
        manquants = [s for s in scenarios if s not in impositions["impacts"]]
        if manquants:
            return {"status": "needs_review", "idea": idea,
                    "reason": f"impacts_imposes absent pour : {', '.join(manquants)}"}
        vars_imposees = list(dict.fromkeys(
            i["variable"] for v in impositions["impacts"].values() for i in v))
        variables_hint = vars_imposees
        variables_hint_count = len(vars_imposees)
        print(f"  [imposé] impacts de la simulation pour {', '.join(scenarios)}"
              + (f", date {impositions['date']:g}" if impositions["date"] is not None else ""))

    print(f"\n=== {idea_id} ===  (persistance : {persistance})")
    print("[1/4] Sélection de variables + type...")
    selection = step1_select_variables_and_type(
        client, idea, variables_hint, variables_hint_count
    )
    variables = [v for v in selection["variables"] if v in VALID_VARS]

    # Filtre dur : la consigne du prompt ("choisis entre 1 et {max_vars}")
    # n'est qu'indicative — le LLM peut la dépasser (observé le 11 juillet
    # 2026 : 4 variables reçues pour un plafond par défaut de 2). Les hints
    # imposés par l'utilisateur sont toujours préservés en priorité.
    max_vars = variables_hint_count if variables_hint_count else 2
    max_vars = max(1, min(4, max_vars))
    # PATCH_S27_V8162 : pas de troncature quand les variables sont imposées
    # (elles sont reprises juste après) : le ⚠ était trompeur.
    if len(variables) > max_vars and not (impositions and impositions["impacts"]):
        hints_valid = [h for h in (variables_hint or []) if h in VALID_VARS]
        kept = list(dict.fromkeys(hints_valid + variables))[:max_vars]
        print(f"  ⚠ {len(variables)} variable(s) reçue(s) au lieu de {max_vars} max "
              f"— troncature (hints préservés).")
        variables = kept

    # PATCH_S27_INJECTION_IMPOSEE : les variables sont celles des impacts imposés.
    if impositions and impositions["impacts"]:
        variables = list(variables_hint)
    type_evenement = selection.get("type_evenement", "systemic")
    # Slug imposé depuis l'id de la queue — le LLM ne l'invente plus
    event_slug = re.sub(r"[^a-z0-9_]", "_", idea_id.lower().strip())
    print(f"  -> variables={variables} type={type_evenement} slug={event_slug}")

    if not variables:
        return {"status": "needs_review", "reason": "aucune variable valide proposée",
                "idea": idea, "selection": selection}

    registre_text = read_registre_text()
    results = []
    archetype_written = False

    for scenario in scenarios:
        try:
            print(f"[2/4] Développement pour {scenario}...")
            available_actors = load_available_actors(scenario)
            # PATCH_S27_V8162 : un slug suffixé d'un autre scénario n'est pas imposé ici
            # (une entrée commune porte les acteurs de tous les scénarios).
            autres_sc = [s for s in SCENARIOS if s != scenario]
            actors_hint_sc = [h for h in (actors_hint or [])
                              if not any(str(h).endswith("_" + s) for s in autres_sc)] or None
            registre_excerpt = get_registre_excerpt_for_variables(
                registre_text, variables, scenario
            )

            # Validation mécanique de zone_hint (12 août 2026, chantier
            # cohérence) : avant ce correctif, zone_hint était passé tel
            # quel au LLM en texte libre, jamais vérifié contre les zones
            # réelles de ce scénario — un slug inventé ou mal orthographié
            # (ou valide pour un AUTRE scénario, mais pas celui-ci) passait
            # sans avertissement. Les zones sont scoping par scénario, donc
            # cette validation doit se refaire à chaque itération, pas une
            # seule fois avant la boucle.
            scenario_zone_hint = zone_hint
            if zone_hint:
                zones_valides = load_all_zones_event(scenario)
                if zone_hint not in zones_valides:
                    print(f"  ⚠ zone_hint '{zone_hint}' introuvable dans "
                          f"geographie/{scenario}.md — ignoré pour ce "
                          f"scénario, le LLM choisit librement.")
                    scenario_zone_hint = None

            previous, issues = None, None
            instance_data = step2_develop_instance(
                client, idea, event_slug, type_evenement, variables, scenario,
                registre_excerpt, available_actors, actors_hint_sc,
                zone_hint=scenario_zone_hint,
            )
            truncate_actors(instance_data, actors_hint_sc, actors_hint_count, available_actors)
            appliquer_impositions(instance_data, idea, scenario)
            appliquer_fiche_article_u3aa(instance_data, idea, scenario)   # U3aa

            etat_contraintes, relance_contraintes = None, False   # PATCH_S30_CONTRAINTES
            for attempt in range(MAX_FIX_ATTEMPTS + 1):
                print(f"[3/4] Validation (essai {attempt + 1})...")
                issues = validate_instance(
                    instance_data, variables, scenario, registre_text, available_actors,
                    max_delta=(WILD_CARD_FORCE_MAX if idea.get("wild_card_impose") is True
                               else MAX_DELTA_LEVEL),   # U4c
                )
                if not issues and attempt < MAX_FIX_ATTEMPTS:   # U3ab
                    issues = _issues_titres_u3ab(instance_data, idea, scenario)
                if not issues:   # PATCH_S30_CONTRAINTES : faits imposés, une réécriture au plus
                    etat_contraintes = verifier_contraintes(instance_data, idea, scenario)
                    if etat_contraintes and not relance_contraintes and attempt < MAX_FIX_ATTEMPTS:
                        relance_contraintes = True
                        issues = ["Fait imposé non respecté, à corriger sans rien changer d'autre : " + v
                                  for v in etat_contraintes]
                if not issues:
                    break
                print("  -> problèmes :")
                for i in issues:
                    print(f"     - {i}")
                if attempt < MAX_FIX_ATTEMPTS:
                    instance_data = step2_develop_instance(
                        client, idea, event_slug, type_evenement, variables, scenario,
                        registre_excerpt, available_actors, actors_hint_sc,
                        previous=instance_data, issues=issues,
                        zone_hint=scenario_zone_hint,
                    )
                    truncate_actors(instance_data, actors_hint_sc, actors_hint_count, available_actors)
                    appliquer_impositions(instance_data, idea, scenario)
                    appliquer_fiche_article_u3aa(instance_data, idea, scenario)   # U3aa

            if issues:
                results.append({
                    "scenario": scenario, "status": "needs_review",
                    "issues": issues, "instance_data": instance_data,
                })
                continue

            for avert in verifier_faits(instance_data, idea, scenario, available_actors):  # PATCH_S27_V818
                print(f"  ⚠ [{scenario}] {avert}")
            for v in etat_contraintes or []:   # PATCH_S30_CONTRAINTES
                print(f"  ⚠ [{scenario}] fait imposé non respecté : {v}")
            for q in _citations_absentes_u3t(instance_data, scenario):   # U3t
                print(f"  ⚠ [{scenario}] citation absente de l'article : « {q} »")
            for champ, nom_sc in _noms_scenario_u3w(instance_data):   # U3w
                print(f"  ⚠ [{scenario}] le nom du scénario « {nom_sc} » apparaît dans {champ} : à retoucher")
            for msg in _anachronismes_u3y(instance_data, idea, scenario):   # U3y
                print(f"  ⚠ [{scenario}] {msg}")
            for nom_abs in _noms_absents_u3aa(instance_data, scenario):   # U3aa
                print(f"  ⚠ [{scenario}] nom propre absent de l'article et du vault : « {nom_abs} »")
            for mot_abs in _mots_titres_u3ab(instance_data, idea, scenario):   # U3ab
                print(f"  ⚠ [{scenario}] mot absent de la description de l'hypothèse ({mot_abs})")

            if idea.get("edition_active") and idea.get("date_imposee") is not None:
                print("  ⚠ edition_active ignoré : la date est imposée par la simulation.")
            elif idea.get("edition_active"):
                apply_edition_active_date(instance_data, idea_id)

            clamp_date_dans_plage(instance_data)

            print("[4/4] Injection...")
            if not dry_run:
                if not archetype_written:
                    write_archetype_file(event_slug, idea, type_evenement, variables,
                                          scenarios, display_name=instance_data.get("nom"))
                    archetype_written = True
                write_instance_file(event_slug, type_evenement, idea, scenario, instance_data)
                regenerate_registre_with_event(
                    scenario, event_slug, variables,
                    instance_data.get("date", idea["date_approximative"]),
                    instance_data["evenement_cle"],
                )
                registre_text = read_registre_text()
            else:
                print(json.dumps(instance_data, ensure_ascii=False, indent=2))

            results.append({"scenario": scenario, "status": "injected",
                             "instance_data": instance_data})

        except Exception as e:
            print(f"  [ERREUR scénario {scenario}] {e}")
            results.append({
                "scenario": scenario, "status": "needs_review",
                "issues": [str(e)], "instance_data": {},
            })

    injected = [r for r in results if r["status"] == "injected"]
    failed   = [r for r in results if r["status"] != "injected"]
    overall  = "needs_review" if failed else "injected"
    return {
        "status": overall,
        "idea": idea,
        "selection": selection,
        "results": results,
        "injected_scenarios": [r["scenario"] for r in injected],
        "failed_scenarios":   [r["scenario"] for r in failed],
    }



# =============================================================================
# MODE AUTO — analyse du vault + génération d'idées d'événements
# =============================================================================

def load_all_zones_event(scenario):
    """Charge toutes les zones d'un scénario depuis geographie/{scenario}.md."""
    path = GEOGRAPHIE_DIR / f"{scenario}.md"
    if not path.exists():
        return {}
    fm, _ = parse_md(path)
    zones_list = fm.get("zones", []) or []
    return {z["slug"]: z for z in zones_list if isinstance(z, dict) and "slug" in z}


def analyze_vault_coverage():
    """
    Analyse la couverture actuelle du vault :
    - Distribution géographique des event_instances (zone → count par scénario)
    - Zones absentes (0 event_instance) par scénario
    - Distribution par type d'événement par scénario
    - Variables les moins couvertes par scénario
    - Liste des evenement_cle existants (anti-doublon)
    """
    geo_coverage  = {}
    geo_absent    = {}
    type_coverage = {}
    var_coverage  = {}
    year_coverage = {}   # scenario → {date (int): count} — dimension
                         # temporelle (backlog Partie 1 #2, 13 août 2026)
    existing_cles = []

    for sc in SCENARIOS:
        geo_coverage[sc] = {}
        type_coverage[sc] = {}
        var_coverage[sc] = {v: 0 for v in VALID_VARS}
        year_coverage[sc] = {}

    if EVENT_INSTANCES_DIR.exists():
        for path in sorted(EVENT_INSTANCES_DIR.glob("*.md")):
            fm, _ = parse_md(path)
            sc = fm.get("scenario", "")
            if sc not in SCENARIOS:
                continue
            loc = fm.get("localisation") or {}
            if isinstance(loc, dict):
                zone = loc.get("zone") or "inconnue"
                geo_coverage[sc][zone] = geo_coverage[sc].get(zone, 0) + 1
            t = fm.get("type_evenement", "inconnu")
            type_coverage[sc][t] = type_coverage[sc].get(t, 0) + 1
            impacts = fm.get("impact_sur_variables", []) or []
            for imp in impacts:
                if isinstance(imp, dict):
                    var = imp.get("variable", "")
                    if var in var_coverage[sc]:
                        var_coverage[sc][var] += 1
            cle = fm.get("evenement_cle", "")
            if cle:
                existing_cles.append(cle)
            try:
                annee = int(fm.get("date"))
            except (TypeError, ValueError):
                annee = None
            if annee is not None:
                year_coverage[sc][annee] = year_coverage[sc].get(annee, 0) + 1

    # Zones absentes
    for sc in SCENARIOS:
        all_zones = load_all_zones_event(sc)
        covered = set(geo_coverage[sc].keys())
        geo_absent[sc] = [slug for slug in all_zones if slug not in covered]

    return {
        "geo_coverage":  geo_coverage,
        "geo_absent":    geo_absent,
        "type_coverage": type_coverage,
        "var_coverage":  var_coverage,
        "year_coverage": year_coverage,
        "existing_cles": existing_cles,
    }


def build_auto_analysis_summary(coverage, scenario_filter=None):
    """Construit le résumé textuel de l'analyse pour le prompt LLM."""
    lines = []

    scenarios = [scenario_filter] if scenario_filter else SCENARIOS

    lines.append("## Couverture géographique actuelle (event_instances)")
    for sc in scenarios:
        geo = coverage["geo_coverage"].get(sc, {})
        if geo:
            top = sorted(geo.items(), key=lambda x: -x[1])[:5]
            lines.append(f"  {sc}: " + ", ".join(f"{z}({n})" for z, n in top))
        else:
            lines.append(f"  {sc}: (aucune)")

    lines.append("")
    lines.append("## Zones sans aucun événement (à couvrir en priorité)")
    for sc in scenarios:
        absent = coverage["geo_absent"].get(sc, [])
        if absent:
            lines.append(f"  {sc}: " + ", ".join(absent[:20]))
            if len(absent) > 20:
                lines.append(f"    ... et {len(absent) - 20} autres")
        else:
            lines.append(f"  {sc}: (toutes les zones ont au moins un événement)")

    lines.append("")
    lines.append("## Couverture par type d'événement")
    for sc in scenarios:
        tc = coverage["type_coverage"].get(sc, {})
        if tc:
            lines.append(f"  {sc}: " + ", ".join(f"{t}({n})" for t, n in sorted(tc.items())))
        else:
            lines.append(f"  {sc}: (aucun)")

    lines.append("")
    lines.append("## Variables les moins couvertes (top 4 par scénario)")
    for sc in scenarios:
        vc = coverage["var_coverage"].get(sc, {})
        least = sorted(vc.items(), key=lambda x: x[1])[:4]
        lines.append(f"  {sc}: " + ", ".join(f"{v}({n})" for v, n in least))

    # Dimension temporelle (backlog Partie 1 #2, portée élargie aux
    # événements le 12 août, codée le 13 août 2026) : bandes larges par
    # scénario pour le signal actionnable, plus détection de concentration
    # par année exacte vault-entier (même logique que côté entités).
    lines.append("")
    lines.append("## Distribution temporelle actuelle (date, bandes larges)")
    for sc in scenarios:
        lines.extend(format_temporal_summary(coverage["year_coverage"].get(sc, {}), sc))

    global_year_counts = {}
    for sc_counts in coverage["year_coverage"].values():
        for year, n in sc_counts.items():
            global_year_counts[year] = global_year_counts.get(year, 0) + n
    concentration_lines = format_concentration_warnings(global_year_counts, "vault entier, tous événements")
    if concentration_lines:
        lines.append("")
        lines.extend(concentration_lines)

    return "\n".join(lines)


def build_scenarios_summary_for_auto(scenario_filter=None):
    """Résumé des scénarios pour le prompt auto."""
    scenarios = [scenario_filter] if scenario_filter else SCENARIOS
    lines = []
    for sc in scenarios:
        ctx = load_scenario_context(sc)
        lines.append(
            f"- {sc}: {ctx['state_of_system']} | tension {ctx['tension_level']}/5 | "
            f"trajectoire {ctx['trajectory']} | {ctx['summary'][:150]}"
        )
    return "\n".join(lines)


def step_auto_generate_ideas(client, n, coverage, scenario_filter=None, variables_hint=None):
    """
    Appelle le LLM pour générer N idées d'événements contextualisées
    en fonction des déséquilibres détectés dans le vault.
    Retourne une liste d'idées au format queue.yaml.

    variables_hint : liste optionnelle de variables imposées par l'utilisateur
    (équivalent du champ "Variables impactées (hint)" du mode custom, mais
    appliqué à toutes les idées générées plutôt qu'à une seule). Un filtre
    dur est appliqué après réception (voir run_auto_mode) pour garantir leur
    présence, la consigne de prompt seule n'étant jamais suffisante (même
    famille que le bug #34).
    """
    analysis = build_auto_analysis_summary(coverage, scenario_filter)
    scenarios_summary = build_scenarios_summary_for_auto(scenario_filter)
    var_summary = build_variables_summary()

    scenario_instruction = ""
    if scenario_filter:
        scenario_instruction = f"\nContrainte : les événements doivent impacter le scénario '{scenario_filter}' (ils peuvent aussi impacter d'autres scénarios si cohérent)."

    variables_instruction = ""
    if variables_hint:
        variables_instruction = (
            f"\nContrainte : chaque idée doit impacter au moins une de ces "
            f"variables imposées par l'utilisateur : {', '.join(variables_hint)}. "
            f"Inclus-les explicitement dans le champ \"variables_hint\" de "
            f"chaque idée (tu peux en ajouter d'autres si pertinent, dans la "
            f"limite du plafond \"variables_hint_count\")."
        )

    existing_cles_txt = "\n".join(f"- {c}" for c in coverage["existing_cles"][:50])
    if not existing_cles_txt:
        existing_cles_txt = "(aucun événement existant)"

    user_content = f"""Tu dois proposer EXACTEMENT {n} idée(s) d'événements custom pour le
projet Ourrassol 2098 — ni plus, ni moins.
Ces idées seront écrites dans queue.yaml pour être inspectées et injectées en mode custom.

## ANALYSE DES DÉSÉQUILIBRES DU VAULT
{analysis}

## SCÉNARIOS DU MONDE
{scenarios_summary}

## VARIABLES DISPONIBLES
{var_summary}

## ÉVÉNEMENTS DÉJÀ EXISTANTS (anti-doublon — ne pas recréer)
{existing_cles_txt}
{scenario_instruction}
{variables_instruction}

## CONSIGNE
- Compense les déséquilibres détectés : couvre les zones géographiques sous-représentées,
  les types d'événements peu présents, les variables peu couvertes, et les
  bandes temporelles sous-représentées (proche/moyen/lointain ci-dessus) —
  sans forcer une répartition parfaitement égale, l'objectif est d'éviter
  qu'une bande ou une année précise ne se retrouve démesurément
  sur-représentée.
- Si une concentration sur une année précise est signalée ci-dessus, évite
  de proposer date_approximative sur cette même année.
- Pour toute idée dont date_approximative sera proche d'aujourd'hui (avant
  2036), privilégie un thème qui pourra naturellement s'ancrer sur une
  tension réelle déjà documentée (l'ancrage précis se fera au développement
  de l'instance, mais une idée clairement rattachable à une dynamique
  documentée a plus de chances d'y parvenir qu'un thème arbitraire) plutôt
  que de viser cette bande pour la seule raison de rééquilibrer la
  distribution.
- Chaque événement doit être cohérent avec les scénarios qu'il impacte.
- Propose des scénarios pertinents pour chaque événement (pas forcément les 6 — seulement
  ceux où l'événement a du sens narrativement).
- Diversifie les types, zones et variables entre les idées proposées.
- Ne recrée pas un événement déjà existant (même thème, même lieu, même période).

Réponds UNIQUEMENT en JSON, sans aucun texte autour, format exact, avec
exactement {n} élément(s) dans "idees" :
{{
  "idees": [
    {{
      "id": "slug_court_sans_espaces",
      "description": "Description détaillée, 2-4 lignes, avec lieu précis et acteurs potentiels.",
      "portee": "locale|regionale|continentale|globale",
      "date_approximative": "AAAA",
      "intensite": "faible|modérée|forte|majeure",
      "persistance": "ephemere|normale|durable|permanente (durée de l'effet : normale sauf si l'événement installe un changement qui dure des décennies, ou au contraire un choc vite oublié)",
      "scenarios": ["scenario1", "scenario2"],
      "variables_hint": ["var1", "var2"],
      "variables_hint_count": 3,
      "acteurs_hint": null,
      "acteurs_hint_count": 2,
      "source": "auto_generated_{datetime.now().strftime('%Y-%m')}",
      "rationale": "Pourquoi cet événement comble un déséquilibre du vault (1 ligne)."
    }}
  ]
}}
"""

    result = call_claude_json(client, "Tu es un assistant de world-building pour Ourrassol 2098.", user_content)
    return result.get("idees", [])


def run_auto_mode(client, dry_run, n=None, scenario_filter=None, variables_hint=None):
    """Mode auto : analyse le vault, génère des idées, les ajoute à queue.yaml."""
    # Garde-fou général : un input() ne doit JAMAIS se déclencher hors d'un
    # vrai terminal. Avant ce fix, --n et --scenario laissés à None (ex:
    # champ GUI optionnel non renseigné, ou valeur par défaut effacée)
    # retombaient sur input() malgré --mode/--n déjà couverts par ailleurs —
    # blocage silencieux garanti en subprocess.Popen sans stdin connecté
    # (même famille que les bugs --mode/--n/--scenario du 11 juillet 2026,
    # cette fois sur le cas où le champ optionnel est vide côté GUI plutôt
    # que le flag absent). sys.stdin.isatty() distingue lancement CLI direct
    # (prompts utiles) de lancement GUI/cron (aucun prompt, valeurs par
    # défaut silencieuses).
    interactive = sys.stdin.isatty()

    if n is None:
        if interactive:
            raw_n = input("Nombre d'idées à générer ? [défaut: 3] : ").strip()
            try:
                n = int(raw_n) if raw_n else 3
                if n < 1:
                    n = 3
            except ValueError:
                n = 3
        else:
            n = 3

    if scenario_filter is None:
        if interactive:
            scenario_raw = input(
                "Scénario ciblé ? (Entrée pour laisser le LLM choisir) [{}] : ".format(
                    "|".join(SCENARIOS)
                )
            ).strip()
            scenario_filter = scenario_raw if scenario_raw in SCENARIOS else None
        # sinon : reste None, pas de contrainte de scénario — comportement
        # équivalent à "Entrée" en interactif.

    # --variables-hint n'a jamais eu de fallback input() (voir plus haut) —
    # None == pas de contrainte, cohérent qu'on soit en tty ou non.
    variables_hint = [v for v in (variables_hint or []) if v in VALID_VARS] or None

    print("\n[1/2] Analyse de la couverture du vault...")
    coverage = analyze_vault_coverage()

    n_evt = sum(len(v) for v in coverage["type_coverage"].values())
    print(f"  {n_evt} event_instance(s) analysée(s)")
    if scenario_filter:
        print(f"  Filtre scénario : {scenario_filter}")
    if variables_hint:
        print(f"  Variables imposées : {', '.join(variables_hint)}")

    print(f"[2/2] Génération de {n} idée(s) d'événements...")
    ideas = step_auto_generate_ideas(client, n, coverage, scenario_filter, variables_hint)

    if not ideas:
        print("Aucune idée générée — vérifier la réponse du LLM.")
        return

    # Filtre dur : même bug que create_entities_and_instances.py (11 juillet
    # 2026) — la consigne de prompt ("génère N idées") n'est qu'indicative,
    # le LLM peut la dépasser. Ici : --n 1 demandé, 5 idées reçues sur un
    # run réel.
    if len(ideas) != n:
        print(f"  ⚠ {len(ideas)} idée(s) reçue(s) au lieu de {n} demandée(s) "
              f"— troncature au nombre exact demandé.")
        ideas = ideas[:n]

    # Filtre dur (même famille que le bug #34) : la consigne de prompt sur
    # les variables imposées n'est qu'indicative — on garantit leur présence
    # dans le variables_hint de chaque idée plutôt que de faire confiance
    # au LLM, en préservant ce que le LLM a lui-même proposé en plus.
    if variables_hint:
        for idea in ideas:
            existing = idea.get("variables_hint") or []
            if isinstance(existing, str):
                existing = [existing]
            existing = [v for v in existing if v in VALID_VARS]
            merged = list(dict.fromkeys(variables_hint + existing))
            idea["variables_hint"] = merged
            count = idea.get("variables_hint_count") or 2
            if count < len(merged):
                idea["variables_hint_count"] = min(4, len(merged))

    # Nettoyer le champ rationale (informatif uniquement, pas dans la queue)
    queue_ideas = []
    for idea in ideas:
        rationale = idea.pop("rationale", "")
        # Persistance (27 septembre 2026) : une valeur non reconnue proposée
        # par le LLM retombe sur "normale" ICI, au moment de l'écriture en
        # queue -- sinon l'idée partirait en needs_review à l'injection.
        pers = dyn.normaliser_persistance(idea.get("persistance"))
        idea["persistance"] = pers if pers in dyn.PERSISTANCE else dyn.PERSISTANCE_DEFAUT
        queue_ideas.append(idea)
        print(f"  ✓ {idea.get('id')} — {idea.get('portee')} | {idea.get('date_approximative')} | scénarios: {idea.get('scenarios')}")
        if rationale:
            print(f"    → {rationale}")

    if dry_run:
        print("\n[DRY-RUN] Idées générées (non écrites dans queue.yaml) :")
        print(yaml.dump({"queue": queue_ideas}, allow_unicode=True, default_flow_style=False))
        return

    # Ajouter à la suite de queue.yaml (pas d'écrasement)
    existing = load_yaml_list(QUEUE_PATH, key="queue")
    merged = existing + queue_ideas
    QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    QUEUE_PATH.write_text(
        yaml.dump({"queue": merged}, allow_unicode=True, sort_keys=False, default_flow_style=False),
        encoding="utf-8"
    )

    print(f"\n{len(queue_ideas)} idée(s) ajoutée(s) à {QUEUE_PATH}")
    print("→ Inspectez queue.yaml, puis relancez en mode custom pour injecter.")


def _enregistrer_resultat_idea(outcome):
    """Écrit le résultat d'un process_idea() dans processed.yaml/
    needs_review.yaml -- factorisé le 3 septembre 2026 (chantier
    "Injecter un événement depuis un article") pour être partagé entre
    run_custom_mode (boucle sur queue.yaml) et run_single_idea_mode
    (une seule idée fournie directement, hors queue). Logique inchangée,
    déplacée telle quelle depuis run_custom_mode. Retourne le nombre de
    scénarios injectés (pour le total du mode queue)."""
    injected_scenarios = outcome.get("injected_scenarios", [])
    failed_scenarios   = outcome.get("failed_scenarios", [])

    if injected_scenarios:
        append_yaml_list(PROCESSED_PATH, {
            "idea": outcome["idea"],
            "selection": outcome.get("selection"),
            "injected_scenarios": injected_scenarios,
            "status": "injected" if not failed_scenarios else "partial",
        }, key="processed")

    if failed_scenarios:
        append_yaml_list(NEEDS_REVIEW_PATH, {
            "idea": outcome["idea"],
            "selection": outcome.get("selection"),
            "failed_scenarios": failed_scenarios,
            "results": [r for r in outcome.get("results", [])
                        if r["scenario"] in failed_scenarios],
            "status": "needs_review",
        }, key="needs_review")

    # Cas extrême : 0 résultats (erreur avant la boucle scénarios)
    if not injected_scenarios and not failed_scenarios:
        append_yaml_list(NEEDS_REVIEW_PATH, outcome, key="needs_review")

    return len(injected_scenarios)


def run_custom_mode(client, dry_run):
    """Mode custom : traite la queue.yaml existante."""
    queue = load_yaml_list(QUEUE_PATH, key="queue")
    if not queue:
        print(f"Queue vide ({QUEUE_PATH}). Rien à faire.")
        print("→ Utilisez le mode auto pour générer des idées, ou remplissez queue.yaml manuellement.")
        return

    remaining = []
    total_injected = 0

    for idea in queue:
        try:
            outcome = process_idea(client, idea, dry_run=dry_run)
        except Exception as e:
            outcome = {"status": "needs_review", "idea": idea, "error": str(e)}

        if dry_run:
            print(json.dumps(outcome, ensure_ascii=False, indent=2, default=str))
            remaining.append(idea)
            continue

        total_injected += _enregistrer_resultat_idea(outcome)

    if not dry_run:
        save_queue_with_template(remaining)
        print(f"\nTerminé. Voir {PROCESSED_PATH} et {NEEDS_REVIEW_PATH}.")
        if total_injected > 0:
            run_post_injection_cycle()


REQUIRED_IDEA_FIELDS = ["id", "description", "portee", "date_approximative", "intensite"]


def run_single_idea_mode(client, idea, dry_run, json_output):
    """Mode --idea : injecte UNE idée fournie directement en JSON, sans
    passer par queue.yaml -- ajouté le 3 septembre 2026 (chantier
    "Injecter un événement depuis un article"), pour un lancement
    synchrone depuis app.py (écran GUI qui pré-remplit une idée à partir
    d'un article existant, cf. audit_sujets_edition.py --json). Même
    pipeline que run_custom_mode (process_idea + _enregistrer_resultat_idea
    + cycle post-injection), mais UNE idée à la fois, jamais lue/écrite
    dans queue.yaml -- la traçabilité passe uniquement par processed.yaml/
    needs_review.yaml, comme pour le mode queue."""
    missing = [f for f in REQUIRED_IDEA_FIELDS if not idea.get(f)]
    if missing:
        result = {"ok": False, "error": f"Champs requis manquants : {', '.join(missing)}"}
        if json_output:
            print(json.dumps(result, ensure_ascii=False))
        else:
            print(f"[erreur] {result['error']}")
        raise SystemExit(1)

    try:
        outcome = process_idea(client, idea, dry_run=dry_run)
    except Exception as e:
        outcome = {"status": "needs_review", "idea": idea, "error": str(e)}

    if dry_run:
        if json_output:
            print(json.dumps({"ok": True, "dry_run": True, "outcome": outcome},
                              ensure_ascii=False, default=str))
        else:
            print(json.dumps(outcome, ensure_ascii=False, indent=2, default=str))
        return

    total_injected = _enregistrer_resultat_idea(outcome)
    if total_injected > 0:
        run_post_injection_cycle()

    if json_output:
        print(json.dumps({
            "ok": True,
            "status": outcome.get("status"),
            "injected_scenarios": outcome.get("injected_scenarios", []),
            "failed_scenarios": outcome.get("failed_scenarios", []),
        }, ensure_ascii=False))
    else:
        print(f"\nTerminé. {total_injected} scénario(s) injecté(s). "
              f"Voir {PROCESSED_PATH} et {NEEDS_REVIEW_PATH}.")



# ---------------------------------------------------------------------------
# Cycle post-injection automatique
# ---------------------------------------------------------------------------

def run_post_injection_cycle():
    """
    Lance automatiquement le cycle post-injection :
      extract_localisation.py → review_localisation.py --auto-resolve → validate.py
    Appelé après chaque injection réussie (hors dry-run).
    """
    generator_dir = Path(__file__).resolve().parent
    steps = [
        ("extract_localisation", [sys.executable, str(generator_dir / "extract_localisation.py")]),
        ("review_localisation",  [sys.executable, str(generator_dir / "review_localisation.py"), "--auto-resolve"]),
        ("validate",             [sys.executable, str(generator_dir / "validate.py")]),
    ]

    print("\n" + "═" * 60)
    print("CYCLE POST-INJECTION")
    print("═" * 60)

    for name, cmd in steps:
        print(f"\n→ {' '.join(cmd[1:])}")
        result = subprocess.run(cmd, cwd=str(generator_dir))
        if result.returncode != 0:
            print(f"  [WARN] {name} s'est terminé avec le code {result.returncode}.")
            print("  → Vérifiez manuellement avant de continuer.")
            break
    else:
        print("\n✓ Cycle post-injection terminé.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true",
                         help="Appelle le LLM et valide, mais n'écrit rien sur disque.")
    parser.add_argument("--mode", choices=("custom", "auto"), default=None,
                         help="Mode de fonctionnement. Si omis, demandé interactivement "
                              "(input()) — nécessaire pour un lancement non-interactif "
                              "(GUI Flask, cron) où aucun stdin n'est disponible.")
    parser.add_argument("--n", type=int, default=None,
                         help="Mode auto uniquement : nombre d'idées d'événements à "
                              "générer (ajoutées à queue.yaml, pas injectées directement). "
                              "Si omis, demandé interactivement.")
    parser.add_argument("--scenario", choices=SCENARIOS, default=None,
                         help="Mode auto uniquement : oriente les idées vers ce scénario "
                              "(pas une contrainte dure — le LLM peut aussi proposer "
                              "d'autres scénarios en plus si cohérent). Sans effet en "
                              "mode custom.")
    parser.add_argument("--variables-hint", nargs="+", choices=VALID_VARS, default=None,
                         help="Mode auto uniquement : variables systémiques imposées, "
                              "garanties présentes dans le variables_hint de chaque idée "
                              "générée (équivalent du champ du mode custom, appliqué à "
                              "toutes les idées du lot). Si omis, le LLM choisit "
                              "librement. Sans effet en mode custom.")
    parser.add_argument("--idea", default=None,
                         help="Idée unique fournie en JSON (mêmes champs qu'une entrée "
                              "de queue.yaml), injectée directement sans passer par la "
                              "queue. Ajouté le 3 septembre 2026 pour app.py (écran "
                              "'Injecter un événement depuis un article'). Prioritaire "
                              "sur --mode/custom/auto si fourni.")
    parser.add_argument("--json", action="store_true",
                         help="Avec --idea : sortie JSON sur une seule ligne finale "
                              "(même convention que set_ton_personnel.py --json), pour "
                              "consommation par app.py. Sans effet en mode custom/auto.")
    args = parser.parse_args()

    print("=" * 60)
    print("OURRASSOL 2098 — Injection événements custom")
    print("=" * 60)
    if args.dry_run:
        print("(mode --dry-run : rien ne sera écrit)")

    client = get_client()

    if args.idea is not None:
        try:
            idea = json.loads(args.idea)
        except json.JSONDecodeError as e:
            msg = f"--idea n'est pas un JSON valide : {e}"
            if args.json:
                print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False))
            else:
                print(f"[erreur] {msg}")
            sys.exit(1)
        run_single_idea_mode(client, idea, dry_run=args.dry_run, json_output=args.json)
        return

    # Même correctif que create_entities_and_instances.py (11 juillet 2026,
    # bug GUI "Create entities custom") : --mode évite le blocage sur input()
    # quand lancé depuis app.py (subprocess.Popen sans stdin connecté).
    mode = args.mode
    if mode is None:
        if not sys.stdin.isatty():
            # Contrairement à --n/--scenario, pas de défaut silencieux
            # raisonnable ici : "custom" et "auto" ont des effets très
            # différents (injection directe vs simple suggestion). Deviner
            # serait plus dangereux qu'un échec explicite.
            print("\n[ERREUR] --mode requis (custom|auto) hors terminal interactif "
                  "— aucun défaut silencieux possible entre ces deux modes.")
            sys.exit(1)
        mode = input("\nMode : custom ou auto ? [custom/auto] : ").strip().lower()
        while mode not in ("custom", "auto"):
            mode = input("Réponds 'custom' ou 'auto' : ").strip().lower()
    else:
        print(f"\nMode : {mode} (fourni via --mode)")

    if mode == "custom":
        run_custom_mode(client, dry_run=args.dry_run)
    else:
        # Même bug corrigé le 11 juillet 2026 (repéré par l'utilisateur :
        # "je ne choisis rien" en mode auto GUI) — run_auto_mode() avait
        # 2 input() non couverts (nombre d'idées, scénario ciblé), bloquant
        # silencieusement tout lancement depuis le GUI.
        run_auto_mode(client, dry_run=args.dry_run, n=args.n,
                       scenario_filter=args.scenario,
                       variables_hint=args.variables_hint)


if __name__ == "__main__":
    main()
