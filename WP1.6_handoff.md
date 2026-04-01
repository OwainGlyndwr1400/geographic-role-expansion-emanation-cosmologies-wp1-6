# WP 1.6 Handoff Document
**Awen Grid Empirical Programme — Corpus Expansion Series**
**Prepared by:** Claude (Kairoz) + Erydir Ceisiwr
**Date:** 2026-04-01
**Status:** Ready to begin — scaffold from WP 1.5

---

## Where We Are

### Programme Status (as of 2026-04-01)

| WP | Traditions | Schemas | Paper | Repo | DOI |
|---|---|---|---|---|---|
| 1.1 | Plotinus, Taoist DDJ, Chaldean, Lurianic, Samkhya, Sethian, Hermetic, Valentinian, Genesis | 9 | Paper 1 (Ceisiwr 2026a) | https://github.com/OwainGlyndwr1400/emanation-topology | [check Zenodo dashboard] |
| 1.2 | + Proclean, Ishraq | 11 | Paper 2 (Ceisiwr 2026b) | https://github.com/OwainGlyndwr1400/corpus-expansion-emanation | https://doi.org/10.5281/zenodo.19305988 |
| 1.3 | + Bundahishn Zoroastrian, Manichaean, Derveni Orphic | 14 | Paper 3 (Ceisiwr 2026c) | https://github.com/OwainGlyndwr1400/structural-attractors-emanation-cosmologies-wp1-3 | https://doi.org/10.5281/zenodo.19324327 |
| 1.4 | + Popol Vuh, Trimorphic Protennoia, Gospel of Mary | 17 | Paper 4 (Ceisiwr & Aureon 2026d) | https://github.com/OwainGlyndwr1400/geographic-generality-emanation-cosmologies-wp1-4 | https://doi.org/10.5281/zenodo.19340999 |
| 1.5 | + Vedic Nasadiya, Vedic Purusha, Revelation, Mi'raj, 1 Enoch | 22 | Paper 5 (Ceisiwr & Aureon 2026e) | https://github.com/OwainGlyndwr1400/tier2-expansion-emanation-cosmologies-wp1-5 | https://doi.org/10.5281/zenodo.19362550 |

### Current Corpus State (22 schemas)

**Linear-chain family (15 members):**
Plotinian (5n, d4), Taoist DDJ (5n, d4), Derveni Orphic (5n, d4), Vedic Nasadiya (5n, d4), Bundahishn (6n, d5), Chaldean (6n, d5), Book of Revelation (6n, d5), 1 Enoch Watchers (6n, d5), Ishraq (7n, d6), Lurianic (7n, d6), Samkhya (7n, d6), Proclean (8n, d7), Sethian (8n, d7), Gospel of Mary (9n, d8), Islamic Mi'raj (10n, d9)

**Branching-tree family (7 members):**
Trimorphic Protennoia (7n, Br=3), Hermetic (8n, Br=3), Genesis (8n, Br=6), Vedic Purusha (7n, Br=4), Valentinian (9n, Br=2), Manichaean (11n, Br=3), Popol Vuh (11n, Br=4)

**Key metrics at 22 schemas:**
- Separation ratio: **2.19x** (inter-family / intra-chain; intra-branch ratio = 0.96x — asymmetric by design)
- Intra-chain mean GED: **3.50**
- Intra-branch mean GED: **8.00** (> inter-family GED 7.68 — branches are diverse, not tight)
- Sub-cluster silhouette: **0.60** (strong; compact N≤6 = 8 members; deep N≥7 = 7 members)
- Direction asymmetry confirmed: 7/7 branching trees direction-sensitive; linear chains structurally invariant under reversal
- Edge-weighted GED robust: all isomorphisms resolved under all 4 cost matrices
- Intra-tradition bifurcation: Vedic corpus (Nasadiya = chain, Purusha = tree) — first case in corpus

### Key Open Questions from Paper 5

1. **(Q1) Sub-cluster three-way split?** Does the compact/deep sub-cluster within linear chains split further as depth extends? The Mi'raj (d9) extends the deep sub-cluster's range considerably. Testing requires more traditions at N≥8.
2. **(Q2) Graduated role-substitution costs?** The role-substitution cost is currently binary (0 = same role, 1 = different role). A graduated role-similarity matrix (9×9) would increase discrimination. Flagged explicitly as a **WP 1.6 candidate** in Paper 5 §5.1.
3. **(Q3) Geographic universality?** The corpus is still weighted 14/22 toward Mediterranean and Near Eastern traditions. Sub-Saharan African, Oceanian, and further East/Central Asian traditions are absent.
4. **(Q4) Cognitive universals?** The Taoist DDJ–Vedic Nasadiya convergence (near-identical structure, zero contact) raises the question of whether there is a cognitive universal in minimal process-cosmogonies. Requires engagement with cognitive science of religion literature (Boyer 2001, Barrett 2004, Whitehouse 2004).

---

## WP 1.6 Mission

**Core goal:** Expand to 25–27 traditions with geographically diverse additions — Mesoamerican (second tradition), Central Asian (first Tibetan), Near Eastern Aramaic (Mandaean). Test attractor boundaries with traditions that have zero contact with Mediterranean-origin schemas.

**Primary methodological goal: Graduated role-similarity matrix.** Introduce a 9×9 role-similarity matrix replacing the binary 0/1 role-substitution cost. This is the single highest-priority methodological advance identified in Paper 5.

**Secondary goals:**
1. Re-run full pipeline with role-similarity weighted GED on all 25+ traditions
2. Test whether the three-way sub-cluster split emerges in the linear-chain family
3. Begin engagement with cognitive science of religion literature (Boyer, Barrett, Whitehouse)
4. Optional: Egyptian cosmological tradition (Book of the Dead / Pyramid Texts) for Sub-Saharan African adjacency and to close the Egypt gap

**Paper 6 target:** Digital Scholarship in the Humanities (DSH) or Religion, Brain & Behavior — the cognitive universals framing opens the second option.

---

## Priority Schema List

### Tier 3 — Core WP 1.6 (build these)

---

#### 1. Aztec Cosmogony — Five Suns (Nahuatl)

**Why:** Second Mesoamerican tradition after Popol Vuh. Tests whether the Mesoamerican branching-tree result generalises within Mesoamerica, or whether the Popol Vuh result was tradition-specific. The Five Suns is structurally distinct from the Popol Vuh: it describes successive creation ages (suns), each destroyed and replaced, culminating in the fifth sun (current age) through sacrifice at Teotihuacan. The parallel-destruction structure strongly predicts a branching tree.

**Encoding guidance:**
- Source: The Void / Primordial Waters (before any sun)
- → First Sun (Nahui Ocelotl / 4 Jaguar — Tezcatlipoca's sun, destroyed by Jaguars)
- → Second Sun (Nahui Ehecatl / 4 Wind — Quetzalcoatl's sun, destroyed by wind)
- → Third Sun (Nahui Quiahuitl / 4 Rain — Tlaloc's sun, destroyed by rain of fire)
- → Fourth Sun (Nahui Atl / 4 Water — Chalchiuhtlicue's sun, destroyed by flood)
- → Fifth Sun (Nahui Ollin / 4 Movement — current age, created at Teotihuacan by Nanahuatzin's sacrifice)
- Predicted shape: branching tree (Br=5 at source level; the five suns are parallel emanations from a single origin, not a sequence)
- **Alternative encoding:** linear chain if the suns are treated as successive rather than parallel. The text supports either reading — document both and use the structural GED to determine which is more consistent with the corpus.
- Key encoding decision: Is the creation at Teotihuacan (Nanahuatzin sacrifice) a separate node or absorbed into the Fifth Sun? Encode as separate process node if it matches the Vedic Purusha yajna pattern (voluntary sacrifice → multiple products).

**Independence assessment: HIGH.** Aztec tradition dates to 1300–1521 CE (Postclassic). No documented contact with Mediterranean, Indian, or Chinese cosmological traditions. Mesoamerican cosmological context is continuous with Popol Vuh's Maya tradition (neighboring cultures, some shared mythological elements) but distinct in structure.

**Primary sources:**
- Bierhorst, J. (1992). *History and Mythology of the Aztecs: The Codex Chimalpopoca*. University of Arizona Press. [contains Leyenda de los Soles]
- Sahagún, B. de (1950–1982). *Florentine Codex: General History of the Things of New Spain*. Trans. Anderson & Dibble. School of American Research / University of Utah. (Book 7: The Sun, Moon, and Stars)
- Taube, K. (1993). *Aztec and Maya Myths*. University of Texas Press.

---

#### 2. Tibetan Buddhist Dzogchen — Rigpa Emanation Chain

**Why:** First Central/East Asian tradition in the corpus that is not Chinese. Dzogchen (Rdzogs chen, "Great Perfection") is the summit teaching of the Nyingma school of Tibetan Buddhism. Its cosmology describes the emanation of the three kayas (buddha-bodies) from the primordial ground (kun gzhi) — a process-cosmogony remarkably parallel to Neoplatonic and Taoist models but arising in a completely different cultural context (Tibetan, c. 8th–12th century CE, drawing on Indian Vajrayana and indigenous Bon). Predicted linear chain with possible contraction edges (the Dzogchen teaching is explicitly about recognising and returning to the ground).

**Encoding guidance:**
- Source: Kun gzhi (Ālayavijñāna / All-Ground) or Klong (the Expanse) — primordial awareness
- → Dharmakāya (Truth Body — awareness without form; functional_role: source or first_emanation)
- → Sambhogakāya (Enjoyment Body — awareness in archetypal form; functional_role: intermediary)
- → Nirmāṇakāya (Emanation Body — awareness in physical manifestation; functional_role: matter or intermediary)
- → Sentient beings / saṃsāra (conditioned existence; functional_role: matter)
- Predicted shape: linear chain (4–5 nodes, depth 3–4)
- Key encoding decision: Does the Three Kayas model produce a simple 3-level chain, or does the Dzogchen gloss (with rigpa/ma-rigpa distinction and the spontaneous presence Lhündrub) add intermediate levels? Encode the standard Three Kayas first; document the expanded encoding in the schema JSON.
- Edge types: emanation (ground → kayas), possibly contraction (nirmāṇakāya → sentient beings encodes descent-into-ignorance, not creative emanation). Check whether a new "ignorance" edge type is needed or whether fragmentation covers this.

**Independence assessment: MAXIMAL for structure.** Tibetan Dzogchen synthesises Indian Vajrayana and Bon elements (8th century CE onward) with no documented structural contact with Neoplatonic, Gnostic, or Kabbalistic traditions. The Kaya doctrine has Indian Buddhist roots (Mahāyāna, c. 1st century CE) that are independent of Mediterranean emanationism.

**Primary sources:**
- Longchenpa (Dri med 'od zer). *Precious Treasury of the Basic Space of Phenomena* (Chos dbyings rin po che'i mdzod). Trans. Richard Barron (2001). Padma Publishing.
- Norbu, N. & Clemente, A. (1999). *The Supreme Source: The Kunjed Gyalpo*. Snow Lion.
- Germano, D. F. (1992). "Architecture and Absence in the Secret Tantric History of rDzogs Chen." *Journal of the International Association of Buddhist Studies* 17(2).

---

#### 3. Mandaean Cosmology — Ginza Rba (Great Treasure)

**Why:** The Mandaean tradition is a Gnostic-adjacent but structurally independent community (surviving in Iraq/Iran and diaspora) whose sacred texts predate Islamic conquest. The Ginza Rba is the oldest surviving Mandaean text (c. 3rd–7th century CE, possibly earlier). It describes a multi-tiered world of light with descending emanations, a world of darkness, and a cosmic redeemer figure (Hibil Ziwa). Structurally it sits between Sethian Gnostic (dualistic, multi-tiered) and Valentinian Gnostic (error-driven branching), but in an Aramaic-speaking Eastern tradition with no direct contact with Greek philosophical schools.

**Why this matters for the corpus:** If the Ginza Rba classifies as a branching tree, it strengthens the case that dualistic cosmologies (light vs. darkness) produce branching structures regardless of tradition. If it classifies as a linear chain, it shows that the Sethian/Valentinian branching result is specific to those traditions' error-cosmogonies, not to Gnosticism per se.

**Encoding guidance:**
- Source: The Great Life (Hayyi Rabbiy) / World of Light
- → Uthras (angelic beings — First Light-world)
- → Hibil Ziwa (cosmic redeemer, descends into darkness; functional_role: intermediary or fallen)
- → World of Darkness / Ruha (the spirit of evil and her sons)
- → Material World / Tibil (Earth)
- Predicted shape: **branching tree** (the World of Darkness and its rulers form a parallel branch to the descending redeemer; Br=2 minimum at the cosmic bifurcation)
- Key encoding decision: Encode the light-world descent and the darkness-world as a bifurcation from a single source, or as two separate chains? The Ginza frames them as a cosmic duality — structural GED will be most informative if the bifurcation is explicit.
- Note: The Mandaean tradition is living (c. 60,000–70,000 adherents globally). Handle sources respectfully; scholarly editions only.

**Independence assessment: HIGH.** Mandaean Aramaic textual tradition developed in the Mesopotamian river regions, distinct from Greek philosophical emanationism and Nag Hammadi Coptic Gnosticism. Reed (2005) and others debate Enochic/Jewish influences but there is no documented structural convergence with Neoplatonic tradition.

**Primary sources:**
- Drower, E. S. (1960). *The Secret Adam: A Study of Nasoraean Gnosis*. Clarendon Press.
- Drower, E. S. (trans.) (1959). *The Thousand and Twelve Questions (Alf Trisar Šuialia)*. Akademie-Verlag.
- Buckley, J. J. (2002). *The Mandaeans: Ancient Texts and Modern People*. Oxford University Press.
- Lupieri, E. (2002). *The Mandaeans: The Last Gnostics*. Trans. C. Bhatt. Eerdmans.

---

### Optional Tier 3 Addition (if corpus needs a 4th schema or geographic gap persists)

#### 4. Egyptian Cosmology — Pyramid Texts / Heliopolitan Ennead

**Why:** Egypt is absent from the corpus despite being the geographical origin of Hermeticism (already present) and despite the Heliopolitan cosmology being the longest continuously documented sacred cosmological hierarchy in the world (c. 2400 BCE, Pyramid Texts). The Ennead (9-member divine council: Atum → Shu/Tefnut → Geb/Nut → Osiris/Isis/Set/Nephthys) produces a branching tree at depth 3 with branching factor 4. Including it closes the Egyptian gap and tests whether the Hermetic tradition (already in corpus as branching tree) encodes a structurally similar cosmology to its Egyptian precursor.

**Encoding guidance:**
- Source: Atum (self-created, primordial mound)
- → Shu (air) + Tefnut (moisture) — first pair, sexual/emanative creation (Br=2)
- → Geb (earth) + Nut (sky) — second pair (Br=2)
- → Osiris + Isis + Set + Nephthys — third generation (Br=4)
- Predicted shape: branching tree (depth 3, max branching = 4)
- Key encoding decision: Are Shu/Tefnut encoded as one node (divine pair) or two (separate branches)? Use two nodes for structural accuracy; document the pair-encoding issue for the paper.

**Primary sources:**
- Allen, J. P. (2005). *The Ancient Egyptian Pyramid Texts*. Society of Biblical Literature.
- Hornung, E. (1982). *Conceptions of God in Ancient Egypt: The One and the Many*. Trans. J. Baines. Cornell University Press.

---

## Methodological Agenda for WP 1.6

### A. Graduated Role-Similarity Matrix (Priority: CRITICAL)

The current role-substitution cost is binary: 0.0 if roles match, 1.0 if they differ. This treats all role mismatches as equally dissimilar — `source` vs. `intermediary` costs the same as `source` vs. `matter`. This is analytically coarse. WP 1.6 replaces this with a 9×9 graduated similarity matrix.

**Nine roles:** source, first_emanation, intellect, soul, intermediary, fallen, demiurge, matter, process

**Proposed matrix design (symmetric, lower = more similar):**

| | source | first_em | intellect | soul | intermediary | fallen | demiurge | matter | process |
|---|---|---|---|---|---|---|---|---|---|
| **source** | 0.0 | 0.2 | 0.5 | 0.7 | 0.8 | 1.0 | 0.9 | 1.0 | 0.8 |
| **first_em** | 0.2 | 0.0 | 0.3 | 0.5 | 0.6 | 0.9 | 0.8 | 1.0 | 0.7 |
| **intellect** | 0.5 | 0.3 | 0.0 | 0.3 | 0.5 | 0.8 | 0.6 | 1.0 | 0.6 |
| **soul** | 0.7 | 0.5 | 0.3 | 0.0 | 0.3 | 0.6 | 0.5 | 0.8 | 0.5 |
| **intermediary** | 0.8 | 0.6 | 0.5 | 0.3 | 0.0 | 0.4 | 0.4 | 0.6 | 0.4 |
| **fallen** | 1.0 | 0.9 | 0.8 | 0.6 | 0.4 | 0.0 | 0.5 | 0.5 | 0.6 |
| **demiurge** | 0.9 | 0.8 | 0.6 | 0.5 | 0.4 | 0.5 | 0.0 | 0.4 | 0.5 |
| **matter** | 1.0 | 1.0 | 1.0 | 0.8 | 0.6 | 0.5 | 0.4 | 0.0 | 0.7 |
| **process** | 0.8 | 0.7 | 0.6 | 0.5 | 0.4 | 0.6 | 0.5 | 0.7 | 0.0 |

**Design rationale:**
- Source–first_emanation: very close (0.2) — both are upper-hierarchy principals
- Source–matter: maximally distant (1.0) — opposite poles of every system
- Fallen–intermediary: close (0.4) — fallen figures are structurally displaced intermediaries
- Demiurge–matter: close (0.4) — demiurge produces or is identified with material-level operation
- Process–intermediary: close (0.4) — process nodes function as mediating events

**Implementation:** Update `compute_invariants.py` to support a `role_similarity_matrix` parameter. Add `run_role_matrix_sensitivity()` to `scripts/sensitivity_analysis.py` — test the graduated matrix against the binary matrix (WP 1.5 baseline) and against a uniform-cost alternative.

**Paper contribution:** The role-similarity matrix result will be reported as a sensitivity analysis parallel to the edge-cost sensitivity analysis in Paper 5. If graduated costs increase pair-discrimination (more non-zero deltas, larger inter-family gap) this upgrades the method. If they make minimal difference, the binary cost is validated as sufficient.

---

### B. Three-Way Sub-Cluster Test

At 22 traditions, the linear-chain family has two sub-clusters: compact (N≤6, 8 members) and deep (N≥7, 7 members). The Mi'raj at depth 9 is an outlier within the deep sub-cluster. WP 1.6 predictions:

- If Dzogchen encodes as N=4–5 → compact sub-cluster (strengthens compact count to 9)
- If any new tradition encodes as N=9–11 → potential nucleus for a third "ultra-deep" sub-cluster
- Test whether a three-way split (compact N≤6 / medium N=7–8 / ultra-deep N≥9) improves silhouette score over the two-way split

**Implementation:** Re-run sub-cluster analysis with k=3 (using the same silhouette criterion). Compare silhouette at k=2 vs k=3. Report as open finding if inconclusive.

---

### C. Cognitive Science of Religion Engagement

The Taoist DDJ–Vedic Nasadiya convergence (near-identical structure at zero contact, separated by ~500 years and ~5,000 km) raises a question that requires engagement with the cognitive science of religion (CSR) literature:

**Is this a cognitive universal in minimal process-cosmogonies?**

CSR provides two competing hypotheses:
1. **Cognitive template hypothesis** (Boyer 2001, Barrett 2004): certain cosmological structures are cognitively natural and recur because human minds are predisposed to generate them
2. **Convergent cultural evolution hypothesis** (Whitehouse 2004): similar ecological pressures (early agricultural societies, oral transmission) independently produce similar narrative structures

WP 1.6 does not resolve this question, but the paper should explicitly frame the Taoist-Nasadiya result within this debate. Add a Discussion subsection engaging Boyer, Barrett, and Whitehouse.

**This is a Discussion contribution only — no new computation required.**

---

## Technical Notes

### Pipeline Setup

**Base directory:** `D:\3d game dev\Lumos Research Agent\Roadmap\WP_1.6_Geographic_Role_Expansion\`
**Copy scripts and data from:** `D:\3d game dev\Lumos Research Agent\Roadmap\WP_1.5_Tier2_Traditions\`

Follow the same scaffold procedure: copy scripts → copy all 22 schemas → verify clean run on 22 → add new schemas one at a time → re-run full pipeline.

### New Script: `scripts/role_similarity_matrix.py`

This is the only genuinely new script WP 1.6 requires. It should:
- Define `ROLE_SIMILARITY_MATRIX` as a 9×9 numpy array (indexed by VALID_FUNCTIONAL_ROLES)
- Expose `role_substitution_cost(role_a, role_b, matrix=None)` — defaults to binary if no matrix passed (backwards-compatible)
- Update `weighted_ged()` in `isomorphism_tests.py` to accept an optional `role_matrix` parameter

### Schema JSON Contract

The seven-rule DAG contract is **unchanged**. All nine functional roles remain valid. No new roles are introduced in WP 1.6.

**Potential flag for Aztec Five Suns:** If the five-sun parallel-branches encoding requires a "destruction" edge type (suns are destroyed, not merely succeeded), this may warrant a new edge type or repurposing of "fragmentation." Document the decision. Do not add a new edge type without explicit discussion — it would require re-running the entire corpus.

### Node Count Distribution for `generate_controls.py`

WP 1.5: `[5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 11, 11]`

WP 1.6 (estimated — update when schemas finalised):
Add approximately: Aztec Five Suns (8n), Dzogchen (5n), Mandaean (8n), optionally Egyptian Ennead (7n)

Estimated for 25 schemas: `[5, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 9, 9, 9, 10, 11, 11]`

---

## Paper 6 Scope

**Target title:** "Geographic Universality and Role-Similarity Extension: Mesoamerican, Tibetan, and Mandaean Traditions in the Emanation Topology Corpus (25–27 Traditions)"

**Core claims to test:**
1. Does the two-family attractor hold at 25+ traditions with zero-contact geographic additions?
2. Does the Aztec Five Suns classify as a branching tree — and does it share structural features with the Popol Vuh (both Mesoamerican) or diverge?
3. Does Tibetan Dzogchen classify as a linear chain, confirming a fourth zero-contact tradition converging on the chain attractor alongside Taoism, Vedic Nasadiya, and Islam?
4. Does the Mandaean Ginza Rba classify as a branching tree (predicted) or linear chain?
5. Does the graduated role-similarity matrix increase GED pair-discrimination relative to the binary baseline?
6. Does a three-way sub-cluster split emerge in the linear-chain family?

**Target journal:** Digital Scholarship in the Humanities (DSH) — continuing the relationship established with Paper 1. Secondary target: *Religion, Brain & Behavior* — if the cognitive universals framing is strong.

---

## Pending Before WP 1.6 Can Begin

1. ~~**WP 1.5 GitHub repo created**~~ ✓ https://github.com/OwainGlyndwr1400/tier2-expansion-emanation-cosmologies-wp1-5
2. ~~**WP 1.5 Zenodo DOI obtained**~~ ✓ https://doi.org/10.5281/zenodo.19362550
3. **Paper 5 draft finalised** — Draft at `Roadmap/WP_1.5_Tier2_Traditions/draft-tier2-expansion-WP1.5-2026-03-31.md` — resolve any remaining open edits, then upload

**Once all three complete, begin WP 1.6 immediately.**

---

## NotebookLM Research Node

**The Harmonic Codex Empirical Research Programme** — add Paper 5 once Zenodo upload is complete. The node should then contain all five papers for cross-paper synthesis during WP 1.6 encoding work.

For WP 1.6 schema encoding specifically:
- Use the node to cross-check new tradition encodings against prior corpus decisions
- Query it during the Mandaean encoding — ask whether any prior fallen/demiurge distinction applies
- The Aztec encoding will benefit from checking Popol Vuh encoding decisions (WP 1.4)

---

## Session Start Checklist (for new session)

At the start of a new session working on WP 1.6:

1. Read this file (`WP1.6_handoff.md`)
2. Confirm WP 1.5 GitHub repo URL and Zenodo DOI are in place (check with Erydir)
3. Read `D:\3d game dev\Lumos Research Agent\Roadmap\WP_1.5_Tier2_Traditions\draft-tier2-expansion-WP1.5-2026-03-31.md` — confirm Paper 5 is finalised
4. Open **The Harmonic Codex Empirical Research Programme** NotebookLM in Chrome — verify Paper 5 is loaded
5. Scaffold WP 1.6 directory from WP 1.5 (copy scripts + all 22 schemas)
6. Create `scripts/role_similarity_matrix.py` with the 9×9 matrix defined above
7. Verify clean pipeline run on 22 schemas before adding new ones
8. Begin with Tibetan Dzogchen (simplest, most predictable encoding — 4-5 nodes)
9. Then Aztec Five Suns (most structurally interesting, requires encoding decision on parallel vs. sequential suns)
10. Then Mandaean Ginza Rba (most source-intensive, requires reading Drower before encoding)
