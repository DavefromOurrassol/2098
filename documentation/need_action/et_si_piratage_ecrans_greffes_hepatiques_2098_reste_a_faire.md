# Reste à faire à la main — piratage_ecrans_greffes_hepatiques_2098

*Généré le 2026-12-20 18:05 par appliquer_et_si.py, à partir de la simulation du 2026-11-11T10:44 (v8.25). Les opérations mécaniques (zones, trajectoires, relations) sont déjà appliquées : ne figure ici que ce qui reste à la main.*

## new_sustainability

### Règle de lore (brouillon)

- [ ] 1. Relire puis ajouter à `documentation/lore_regles.yaml`, section `new_sustainability` (vérifier le format sur une règle existante, par exemple `bruxelles_pas_un_centre`).

```yaml
# section new_sustainability > regles
# contrainte à transformer si besoin : 1 247 personnes en attente de greffes hépatiques sont mentionnées.
# contrainte à transformer si besoin : Date précise : 8 mars 2098.
```

### Articles à relire

Aucun article du vault ne cite une entité touchée ni n'a pour zone une zone changée.

### Pour finir

- [ ] 2. Relecture du lore : `python3 generator/audit_lore.py --scenario new_sustainability` (puis étapes 2 et 3 de Relations & lore si besoin)
- [ ] 3. Résumé du scénario (payant, un appel) : `python3 generator/generate_resume_scenarios.py --scenario new_sustainability`

## Site

- [ ] 4. Si des articles ont été corrigés : `python3 generator/chapos_revues.py`, puis `bash generator/publier_site.sh`

## Non repris ici

Les « possibles » de la passe exhaustive, les tracés de carte et les fiches trouvées par mots-clés restent dans le rapport du simulateur : `documentation/need_action/et_si_piratage_ecrans_greffes_hepatiques_2098.md`.
