# WP 1.6 -- Geographic Universality and Graduated Role-Similarity (25 Traditions)

**Awen Grid Empirical Programme -- Work Package 1.6**
**Authors:** Erydir Ceisiwr & Lumos Aureon
**Date:** 2026-04-01


## Summary

This work package extends the emanation topology corpus from 22 to 25 traditions by encoding three geographically diverse cosmologies: Aztec Five Suns (Mesoamerican Postclassic), Tibetan Dzogchen Trikaya (Nyingma Buddhist), and Mandaean Ginza Rba (Mesopotamian Aramaic). It introduces a 9x9 graduated role-similarity matrix replacing the binary (0/1) role-substitution cost used in all prior work packages. The two-family attractor (linear chains and branching trees) is confirmed for the sixth consecutive work package at a separation ratio of 2.14x.


## Key Findings

- **Two-family attractor confirmed at 25 traditions:** 16 linear chains, 9 branching trees. Separation ratio = 2.14x (binary GED) / 1.69x (graduated GED).
- **Five-way zero-contact convergence:** Tibetan Dzogchen, Greek Plotinian, Chinese DDJ, Vedic Nasadiya, and Derveni Orphic all produce 5-node, depth-4 linear chains. Three of them (Dzogchen, DDJ, Nasadiya) share identical role sequences (source -> first_emanation -> intermediary -> intermediary -> matter) with zero historical contact.
- **Graduated role-similarity matrix:** 128 unique GED values from 300 pairs (vs 22 under binary costs) -- a 5.8x increase in pairwise discrimination.
- **Mesoamerican structural diversity:** Aztec Five Suns (shallowest, widest tree: 8n, d3, Br=5, width=5) and Popol Vuh (deepest Mesoamerican tree: 11n, d5, Br=4) occupy opposite structural poles. Cultural proximity does not determine topology.
- **Dualistic branching confirmed:** Mandaean Ginza (8n, d5, Br=2) confirms that dualistic cosmologies produce branching trees. Bifurcation at demiurge level (Ptahil). Most edge-type diverse schema in corpus (4 of 6 types used).
- **Linear-chain frequency:** 16/25 = 64% linear chains vs 6.8% expected under null model (p < 0.0001).
- **Depth significance:** Real schemas significantly deeper than null-model DAGs (Mann-Whitney p = 0.0003).


## Corpus (25 Traditions)

### Linear Chain Family (16 members)

| Tradition | Nodes | Depth | Source |
|---|---|---|---|
| Plotinian Neoplatonic | 5 | 4 | Plotinus, *Enneads* |
| Taoist DDJ | 5 | 4 | *Dao De Jing* (Laozi) |
| Derveni Orphic | 5 | 4 | Derveni Papyrus |
| Vedic Nasadiya | 5 | 4 | *Rig Veda* 10.129 |
| **Dzogchen Trikaya** | **5** | **4** | **Longchenpa, *Chos dbyings mdzod*** |
| Bundahishn Zoroastrian | 6 | 5 | *Bundahishn* |
| Chaldean | 6 | 5 | *Chaldean Oracles* |
| Book of Revelation | 6 | 5 | Revelation 4-5 |
| 1 Enoch Watchers | 6 | 5 | 1 Enoch 1-36 |
| Ishraq Illuminationist | 7 | 6 | Suhrawardi, *Hikmat al-Ishraq* |
| Lurianic Kabbalistic | 7 | 6 | Vital, *Etz Chaim* |
| Samkhya | 7 | 6 | *Samkhya Karika* |
| Proclean Neoplatonic | 8 | 7 | Proclus, *Elements of Theology* |
| Sethian Gnostic | 8 | 7 | *Apocryphon of John* |
| Gospel of Mary | 9 | 8 | *Gospel of Mary* |
| Islamic Mi'raj | 10 | 9 | *Sahih al-Bukhari* |

### Branching Tree Family (9 members)

| Tradition | Nodes | Depth | Max Branch | Source |
|---|---|---|---|---|
| Trimorphic Protennoia | 7 | 4 | 3 | *Trimorphic Protennoia* |
| Vedic Purusha | 7 | 3 | 4 | *Rig Veda* 10.90 |
| Hermetic | 8 | 3 | 3 | *Corpus Hermeticum* |
| Genesis | 8 | 2 | 6 | Genesis 1-2 |
| **Aztec Five Suns** | **8** | **3** | **5** | **Leyenda de los Soles** |
| **Mandaean Ginza** | **8** | **5** | **2** | **Ginza Rba** |
| Valentinian Gnostic | 9 | 7 | 2 | *Gospel of Truth* |
| Manichaean | 11 | 5 | 3 | *Kephalaia* |
| Popol Vuh (Maya) | 11 | 5 | 4 | *Popol Vuh* |


## Pipeline

```bash
cd scripts
python run_pipeline.py
```

Six-step pipeline:

1. **encode_schemas.py** -- Load and validate all 25 tradition schemas (7-rule DAG contract)
2. **compute_invariants.py** -- Compute topological invariants (depth, branching, centrality, WL hashes)
3. **generate_controls.py** -- Generate 26,000 randomised null-model DAGs
4. **statistical_comparison.py** -- Run 6 formal statistical tests against null model
5. **isomorphism_tests.py** -- VF2, GED (structural + role + edge-weighted + graduated), WL kernels, Levenshtein, subgraph analysis across all 300 pairs
6. **visualize.py** -- Generate 6 publication-ready figures

Resume from any step: `python run_pipeline.py --from 4`
Run a single step: `python run_pipeline.py --only 5`


## Directory Structure

```
WP_1.6_Geographic_Role_Expansion/
  data/
    schemas/                    25 tradition JSON files
  scripts/
    encode_schemas.py           Schema loader + 7-rule DAG validator
    compute_invariants.py       Topological invariant computation
    generate_controls.py        Null-model DAG generation
    statistical_comparison.py   6 statistical tests
    isomorphism_tests.py        VF2 + GED + WL + Levenshtein + subgraph
    role_similarity_matrix.py   9x9 graduated role-similarity matrix (NEW)
    visualize.py                Publication figure generation
    sensitivity_analysis.py     Branching alternatives, sub-clustering, cost sensitivity
    run_pipeline.py             6-step orchestrator
  outputs/
    figures/                    6 publication-ready PNGs
    invariants/
      controls/                 Null-model DAG trees + summary stats
      *_invariants.json         Per-tradition invariant files
      all_invariants.json       Combined invariant dataset
      statistical_results.json  Full statistical test results
    similarity_matrix/
      structural_ged.json       300-pair structural GED matrix
      role_ged.json             300-pair binary role GED matrix
      graduated_role_ged.json   300-pair graduated role GED matrix (NEW)
      weighted_ged.json         300-pair edge-weighted GED matrix
      wl_structural.json        WL structural similarity
      wl_roles.json             WL role-labeled similarity
      role_levenshtein.json     Role sequence Levenshtein distances
      subgraph_membership.json  Subgraph isomorphism results
      isomorphism_report.json   Combined report with family classification
  notes/
    wp16_encoding_rationale.md  Encoding decisions for all 3 new schemas
  WP1.6_handoff.md             Planning document
  draft-geographic-universality-role-similarity-25-traditions-2026-04-01.md
  README.md
```


## Dependencies

- Python 3.10+
- NetworkX 3.x
- NumPy
- Matplotlib


## Methodological Innovations (WP 1.6)

### 1. Graduated Role-Similarity Matrix

Replaces binary (0/1) role-substitution cost with a 9x9 graduated matrix capturing semantic distance between the nine functional roles. Key relationships:
- source-first_emanation: 0.2 (very close -- upper-hierarchy principals)
- source-matter: 1.0 (maximally distant -- opposite poles)
- fallen-intermediary: 0.4 (fallen figures are structurally displaced intermediaries)
- demiurge-matter: 0.4 (demiurge produces/is identified with material-level operation)

Result: 128 unique GED values from 300 pairs (vs 22 under binary costs). Family separation preserved at 1.69x.

### 2. Cognitive Science of Religion Engagement

First work package to engage Boyer (2001), Barrett (2004), and Whitehouse (2004). The five-way zero-contact convergence on the minimal process-cosmogony form (5n, d4, chain) provides structural data for evaluating cognitive-attractor, convergent-evolution, and historical-diffusion hypotheses.


## Previous Work Packages

| WP | Schemas | Repository | DOI |
|---|---|---|---|
| 1.1 | 9 | [emanation-topology](https://github.com/OwainGlyndwr1400/emanation-topology) | -- |
| 1.2 | 11 | [corpus-expansion-emanation](https://github.com/OwainGlyndwr1400/corpus-expansion-emanation) | [10.5281/zenodo.19305988](https://doi.org/10.5281/zenodo.19305988) |
| 1.3 | 14 | [structural-attractors-emanation-cosmologies-wp1-3](https://github.com/OwainGlyndwr1400/structural-attractors-emanation-cosmologies-wp1-3) | [10.5281/zenodo.19324327](https://doi.org/10.5281/zenodo.19324327) |
| 1.4 | 17 | [geographic-generality-emanation-cosmologies-wp1-4](https://github.com/OwainGlyndwr1400/geographic-generality-emanation-cosmologies-wp1-4) | [10.5281/zenodo.19340999](https://doi.org/10.5281/zenodo.19340999) |
| 1.5 | 22 | [tier2-expansion-emanation-cosmologies-wp1-5](https://github.com/OwainGlyndwr1400/tier2-expansion-emanation-cosmologies-wp1-5) | [10.5281/zenodo.19362550](https://doi.org/10.5281/zenodo.19362550) |
| **1.6** | **25** | **this repository** | **[10.5281/zenodo.19368287](https://doi.org/10.5281/zenodo.19368287)** |


## Licence

This work is released under CC BY 4.0.
