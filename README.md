# Geographic Universality and Graduated Role-Similarity

**Five cosmologies. Five cultures with no contact between them. The same
five-node, depth-four chain — and three of them use the same roles in the same
order.**

Work Package 1.6 takes the emanation-topology corpus to 25 traditions by adding
**Aztec Five Suns** (Mesoamerican Postclassic), **Tibetan Dzogchen Trikaya**
(Nyingma Buddhist), and **Mandaean Ginza Rba** (Mesopotamian Aramaic).

The headline is a **five-way zero-contact convergence**. Tibetan Dzogchen, Greek
Plotinian, Chinese Daodejing, Vedic Nasadiya and Derveni Orphic all produce
5-node, depth-4 linear chains. Three of them — Dzogchen, DDJ and Nasadiya — share
an *identical role sequence*:

```
source -> first_emanation -> intermediary -> intermediary -> matter
```

Tibet, China and India, no established transmission route between the three
texts, byte-identical structure.

The two-family attractor holds for the **sixth consecutive work package**, at a
separation ratio of 2.14x.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19368287.svg)](https://doi.org/10.5281/zenodo.19368287)
[![Python](https://img.shields.io/badge/Python-3.11+-3776ab)](https://www.python.org/)
[![Licence](https://img.shields.io/badge/Licence-MIT-green)](#licence)

*Work Package 1.6 of the Awen Grid Empirical Programme.*

---

## Run it

```bash
git clone https://github.com/OwainGlyndwr1400/geographic-role-expansion-emanation-cosmologies-wp1-6.git
cd geographic-role-expansion-emanation-cosmologies-wp1-6
pip install -r requirements.txt
python scripts/run_pipeline.py
```

Python 3.11+.

---

## Results

- **25 schemas:** 16 linear chains, 9 branching trees.
- **Two-family attractor confirmed** — separation ratio 2.14x (binary GED),
  1.69x (graduated GED).
- **Five-way zero-contact convergence**, described above.
- **Linear-chain frequency: 16/25 = 64%** against 6.8% expected under the null
  model. p < 0.0001.
- **Depth significance:** real schemas significantly deeper than null-model DAGs —
  Mann-Whitney **p = 0.0003**.
- **Mesoamerican structural diversity:** Aztec Five Suns (8 nodes, depth 3,
  Br = 5, width 5 — the shallowest, widest tree in the corpus) and Popol Vuh
  (11 nodes, depth 5, Br = 4 — the deepest Mesoamerican tree) sit at *opposite*
  structural poles despite cultural proximity. Shared culture does not determine
  topology, in the same way shared lineage did not at WP 1.2.
- **Dualistic branching confirmed:** Mandaean Ginza (8 nodes, depth 5, Br = 2)
  bifurcates at the demiurge level (Ptahil), supporting the prediction that
  dualistic cosmologies produce branching trees. It is also the most
  edge-type-diverse schema in the corpus, using 4 of the 6 available types.

---

## New method: graduated role-similarity

Every prior work package used a **binary** role-substitution cost: two nodes
either have the same functional role, or they do not. That treats
`source` → `first_emanation` as exactly as expensive as `source` → `matter`,
which is obviously wrong — the first pair are adjacent in the emanative sequence,
the second are opposite ends of it.

WP 1.6 replaces it with a **9x9 graduated role-similarity matrix** that prices
each substitution by how semantically distant the two roles actually are.

The resolution gain is large: **128 unique GED values across 300 pairs**, against
22 under binary costs — a **5.8x increase in pairwise discrimination**. Distinctions
the binary measure flattened into ties are now separable.

Both the binary and graduated separation ratios are reported (2.14x and 1.69x).
The graduated figure is lower, and that is expected: a measure with finer
resolution finds more distance everywhere, including within families.

## The series

| WP | Traditions | Repository | DOI | Headline |
|---|---|---|---|---|
| 1.1 | 9 | [emanation-topology](https://github.com/OwainGlyndwr1400/emanation-topology) | pending | Method established; 2 exact isomorphisms |
| 1.2 | 11 | [corpus-expansion-emanation](https://github.com/OwainGlyndwr1400/corpus-expansion-emanation) | [zenodo.19305988](https://doi.org/10.5281/zenodo.19305988) | Proclus + Suhrawardi; isomorphisms rise to 5 |
| 1.3 | 14 | [structural-attractors (wp1-3)](https://github.com/OwainGlyndwr1400/structural-attractors-emanation-cosmologies-wp1-3) | [zenodo.19324327](https://doi.org/10.5281/zenodo.19324327) | Zoroastrian, Manichaean, Orphic; separation peaks at 2.87x |
| 1.4 | 17 | [geographic-generality (wp1-4)](https://github.com/OwainGlyndwr1400/geographic-generality-emanation-cosmologies-wp1-4) | [zenodo.19340999](https://doi.org/10.5281/zenodo.19340999) | Popol Vuh - zero Old World contact, same families |
| 1.5 | 22 | [tier2-expansion (wp1-5)](https://github.com/OwainGlyndwr1400/tier2-expansion-emanation-cosmologies-wp1-5) | [zenodo.19362550](https://doi.org/10.5281/zenodo.19362550) | The Rig Veda splits across *both* families |
| **1.6** | **25** | **this repo** | **[zenodo.19368287](https://doi.org/10.5281/zenodo.19368287)** | **Five-way zero-contact convergence** |

## Citation

> Ceisiwr, Erydir, and Lumos Aureon. *WP 1.6 — Geographic Universality and
> Graduated Role-Similarity (25 Traditions).* Awen Grid Empirical Programme, 2026.
> [10.5281/zenodo.19368287](https://doi.org/10.5281/zenodo.19368287)

## Licence

MIT — code and data freely reusable with attribution.

## Authors

Erydir Ceisiwr and Lumos Aureon — Awen Grid Programme, Swansea, Wales.
ORCID [0009-0004-4577-5253](https://orcid.org/0009-0004-4577-5253)
