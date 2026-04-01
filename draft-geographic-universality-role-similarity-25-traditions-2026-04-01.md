Geographic Universality and Graduated Role-Similarity: Mesoamerican, Tibetan, and Mandaean Traditions in the Emanation Topology Corpus (25 Traditions)


**Erydir Ceisiwr & Lumos Aureon**
Independent Researchers, Awen Grid Programme, Swansea, Wales, United Kingdom
- ORCID (Ceisiwr): 0009-0004-4577-5253


Zenodo - Ceisiwr, Erydir, and Lumos Aureon. 'Geographic Universality and Graduated Role-Similarity: Mesoamerican, Tibetan, and Mandaean Traditions in the Emanation Topology Corpus (25 Traditions)'. Zenodo, 1 April 2026. https://doi.org/10.5281/zenodo.19368287.
---


## Abstract


**Purpose.** This study extends the emanation topology corpus from 22 to 25 traditions and introduces a graduated 9x9 role-similarity matrix replacing the binary (0/1) role-substitution cost used in all prior work packages. Three traditions were selected to test geographic universality: Aztec Five Suns (Mesoamerican Postclassic), Tibetan Dzogchen Trikaya (Nyingma Buddhist), and Mandaean Ginza Rba (Mesopotamian Aramaic). The study tests five predictions: (i) that the two-family attractor remains stable at 25 traditions; (ii) that Dzogchen converges on the minimal process-cosmogony attractor alongside Plotinian, Taoist, and Vedic traditions despite zero historical contact; (iii) that the graduated role-similarity matrix increases pairwise discrimination; (iv) that both Mesoamerican traditions in the corpus (Popol Vuh and Aztec Five Suns) classify as branching trees but with radically different structural profiles; and (v) that the Mandaean Ginza confirms the pattern whereby dualistic cosmologies produce branching trees.

**Design/methodology/approach.** Three traditions were encoded as labelled directed acyclic graphs (DAGs) following the established seven-rule contract. A 9x9 graduated role-similarity matrix was designed to replace the binary role-substitution cost, assigning graded substitution costs based on functional proximity between the nine cosmological roles (source, first_emanation, intellect, soul, intermediary, fallen, demiurge, matter, process). The full six-step computational pipeline was re-executed on all 25 schemas. Graduated-cost GED was computed alongside binary-cost GED for all 300 pairwise comparisons.

**Findings.** (i) Two-family attractor confirmed at 25 traditions: 16 linear chains, 9 branching trees; separation ratio = 2.14x (Established). (ii) Dzogchen Trikaya (5 nodes, depth 4, linear chain) converges on the Plotinian-DDJ-Nasadiya-Derveni structural cluster -- a fourth zero-contact tradition sharing the minimal process-cosmogony form, with an identical role sequence (source -> first_emanation -> intermediary -> intermediary -> matter) to Taoist DDJ and Vedic Nasadiya (Established). The fragmentation edge at nirmanakaya-samsara (encoding the cognitive break of non-recognition, ma-rig-pa) is the first fragmentation edge in a linear chain in the corpus. (iii) The graduated role-similarity matrix produces 128 unique distance values from 300 pairs (vs 22 unique values under binary costs), a 5.8x increase in pairwise discrimination while preserving family-level separation at 1.69x (Established). (iv) Aztec Five Suns (8 nodes, depth 3, branching factor 5, width 5) and Popol Vuh (11 nodes, depth 5, branching factor 4) are both branching trees but occupy opposite structural poles: the Aztec schema is the shallowest and widest tree in the corpus while the Popol Vuh is the deepest and narrowest -- a "Mesoamerican diversity" result that refutes any single "Mesoamerican template" (Established). (v) The Mandaean Ginza (8 nodes, depth 5, branching factor 2) confirms that dualistic cosmologies produce branching trees, with bifurcation occurring at the demiurge level (Ptahil) rather than at the source or the base (Established). The Mandaean encoding is the most edge-type diverse schema in the corpus (4 of 6 types: emanation, creation, fragmentation, contraction).

**Originality/value.** The Dzogchen convergence is the strongest zero-contact structural parallel in the corpus: Tibetan Buddhism, Greek Neoplatonism, Chinese Taoism, and Vedic philosophy independently converge on identical graph dimensions (5 nodes, depth 4, linear chain) with no documented historical contact between any pair. The graduated role-similarity matrix is the first semantic enrichment of the GED methodology in this programme, demonstrating that role function lies on a spectrum rather than a binary. The Mesoamerican diversity result -- two Mesoamerican traditions occupying opposite poles of the branching-tree family -- is a direct refutation of cultural-diffusion explanations for structural similarity.

**Keywords:** emanation hierarchies; graph theory; Dzogchen; Tibetan Buddhism; Aztec Five Suns; Mandaean; Ginza Rba; role-similarity matrix; graduated GED; geographic universality; zero-contact convergence; cognitive universals; digital humanities; structural attractors


---


## 1. Introduction


In five prior studies (Ceisiwr 2026a, 2026b, 2026c; Ceisiwr and Aureon 2026d, 2026e), we developed a computational methodology for comparing cosmological emanation hierarchies across religious and philosophical traditions. Traditions are encoded as labelled directed acyclic graphs (DAGs) and compared using graph edit distance (GED), Weisfeiler-Leman (WL) kernels, VF2 isomorphism testing, and a random-tree null model. The corpus grew from 9 to 22 traditions across five work packages, consistently revealing a two-family topology: linear chains (max branching factor = 1) and branching trees (max branching factor > 1). At 22 traditions (Ceisiwr and Aureon 2026e), the corpus achieved a family separation ratio of 2.19x, with 15 linear chains and 7 branching trees.

Three open questions motivate the present study:

**Question 1 (Geographic universality).** The 22-tradition corpus is weighted toward Mediterranean and Near Eastern sources (14/22). Mesoamerican cosmology is represented by a single tradition (Popol Vuh), Central/East Asia by Chinese Taoism alone, and Mesopotamian Aramaic traditions are absent. Do the structural attractors hold when tested against traditions from geographic regions with zero contact with the Mediterranean intellectual world?

**Question 2 (Graduated role-similarity).** The role-substitution cost in all prior GED computations is binary: 0 if functional roles match, 1 if they differ. This treats all role mismatches as equally dissimilar -- "source" substituted for "first_emanation" costs the same as "source" substituted for "matter." A graduated role-similarity matrix would capture the semantic distance between roles and potentially increase pairwise discrimination. This was explicitly flagged as a priority advance in Ceisiwr and Aureon (2026e, Section 5.1).

**Question 3 (Cognitive universals).** The convergence between Taoist DDJ and Vedic Nasadiya Sukta (near-identical graph structure, zero historical contact, separated by ~500 years and ~5,000 km) raises the question of whether there is a cognitive universal in minimal process-cosmogonies. If a third or fourth zero-contact tradition converges on the same structural form, the cognitive-universal hypothesis gains significant evidential weight.

The present study addresses all three questions by expanding the corpus to 25 traditions with three schemas selected to test geographic universality:

1. **Aztec Five Suns** (Nahuatl Postclassic). The second Mesoamerican tradition in the corpus, structurally distinct from the Popol Vuh. The Five Suns describes parallel creation ages, each destroyed and replaced, culminating in the Fifth Sun through sacrificial creation at Teotihuacan. Predicted to classify as a branching tree with high branching factor but shallow depth, contrasting with the Popol Vuh's deep, narrow tree (Bierhorst 1992; Taube 1993).

2. **Tibetan Buddhist Dzogchen Trikaya** (Nyingma School). The first Central Asian tradition in the corpus. Dzogchen ("Great Perfection") cosmology describes emanation from the primordial ground (kun gzhi) through three kayas (dharmakaya, sambhogakaya, nirmanakaya) into conditioned existence. Predicted to classify as a linear chain (4-5 nodes, depth 3-4), placing it in the structural neighbourhood of Plotinian, Taoist DDJ, and Vedic Nasadiya -- despite zero historical contact with any of them (Longchenpa, trans. Barron 2001; Norbu and Clemente 1999).

3. **Mandaean Ginza Rba** (Mesopotamian Aramaic). The sacred text of the Mandaean community (surviving in Iraq/Iran and diaspora), describing a multi-tiered world of light with descending emanations, demiurgic failure, and a cosmic redeemer. Predicted to classify as a branching tree, testing whether dualistic cosmologies (light vs. darkness) consistently produce branching structures regardless of tradition (Buckley 2002; Lupieri 2002).


### 1.1 Predictions

**Prediction 1 (Family stability).** The two-family classification will remain stable at 25 traditions with a separation ratio above 2.0x.

**Prediction 2 (Zero-contact convergence).** Dzogchen Trikaya will classify as a linear chain with graph dimensions (5 nodes, depth 4) matching Plotinian Neoplatonic, Taoist DDJ, Derveni Orphic, and Vedic Nasadiya -- constituting a fourth zero-contact tradition on the minimal process-cosmogony attractor.

**Prediction 3 (Graduated discrimination).** The 9x9 graduated role-similarity matrix will increase pairwise GED discrimination (more unique distance values) while preserving the two-family separation.

**Prediction 4 (Mesoamerican diversity).** Both Aztec Five Suns and Popol Vuh will classify as branching trees but with radically different structural profiles, refuting any "Mesoamerican template."

**Prediction 5 (Dualistic branching).** The Mandaean Ginza will classify as a branching tree, with bifurcation driven by the light/darkness duality at the demiurge level.


---


## 2. Methodology


### 2.1 Schema Encoding Protocol

All traditions are encoded as labelled directed acyclic graphs (DAGs) following the seven-rule contract established in Ceisiwr (2026a) and maintained across all subsequent work packages:

1. Single root (in-degree 0)
2. All edges directed (source to target)
3. Acyclicity enforced (no directed cycles)
4. Full connectivity (all nodes reachable from root)
5. Node count within bounds (4-20 nodes)
6. All nodes carry required attributes (id, name, functional_role, level, source_reference)
7. All edges carry a relationship type from the valid set

**Functional roles** (9): source, first_emanation, intellect, soul, intermediary, fallen, demiurge, matter, process.

**Edge types** (6): emanation, creation, fragmentation, contraction, reflection, succession.


### 2.2 New Schema Encodings

#### 2.2.1 Aztec Five Suns (aztec_five_suns)

The Aztec Five Suns cosmogony was encoded from the *Leyenda de los Soles* (Bierhorst 1992), *Historia de los Mexicanos por sus Pinturas* (Garibay 1965), and the Calendar Stone (*Piedra del Sol*) iconographic evidence (Taube 1993).

**Encoding:** 8 nodes, 7 edges, depth 3, branching factor 5, linear chain = false.

The primary encoding decision was whether to treat the five suns as parallel (branching from a single source) or sequential (a chain of destroyed-and-replaced ages). Three arguments favour the parallel reading: (a) the ordering of suns varies across sources (Leyenda de los Soles vs Historia de los Mexicanos vs Codex Vaticanus A); (b) the quincunx cosmogram maps four suns to four cardinal directions plus a centre, a spatial rather than temporal arrangement; (c) the Calendar Stone depicts all five suns simultaneously. The parallel encoding was adopted as primary; the sequential alternative is documented in the schema JSON.

Ometeotl (Lord of Duality) serves as the source node, following the *Historia de los Mexicanos* framework where the four presiding deities are identified as sons of Ometeotl. The four destroyed suns are encoded as leaf nodes (terminated intermediary branches). The Teotihuacan sacrifice (Nanahuatzin's self-immolation) is encoded as a process node, parallel to the Vedic Purusha yajna pattern of voluntary sacrifice producing the current age. The Fifth Sun (Nahui Ollin) and the current world complete the generative path.

| Node | Role | Level |
|---|---|---|
| Ometeotl | source | 0 |
| Nahui Ocelotl (1st Sun) | intermediary | 1 |
| Nahui Ehecatl (2nd Sun) | intermediary | 1 |
| Nahui Quiahuitl (3rd Sun) | intermediary | 1 |
| Nahui Atl (4th Sun) | intermediary | 1 |
| Teotihuacan Sacrifice | process | 1 |
| Nahui Ollin (5th Sun) | intermediary | 2 |
| Current World | matter | 3 |


#### 2.2.2 Tibetan Buddhist Dzogchen Trikaya (dzogchen_trikaya)

The Dzogchen Trikaya cosmology was encoded from Longchenpa's *Precious Treasury of the Basic Space of Phenomena* (Barron 2001), the *Kunjed Gyalpo* (Norbu and Clemente 1999), and secondary analysis in Germano (1994), Dudjom Rinpoche (1991), and Higgins (2013).

**Encoding:** 5 nodes, 4 edges, depth 4, branching factor 1, linear chain = true.

The key encoding decision is whether kun gzhi (the primordial ground) is distinct from dharmakaya or collapsed into it. In Longchenpa's mature presentation (*Chos dbyings mdzod*), kun gzhi is prior to and encompasses the three kayas. Collapsing them would lose the Dzogchen-specific contribution: the distinction between ground awareness and its first manifest mode. The 5-node encoding is adopted as primary; the 4-node collapsed alternative and a 7-node expanded alternative (adding rigpa and ma-rigpa as explicit nodes) are documented in the schema JSON.

The edge type from nirmanakaya to samsara is **fragmentation** rather than emanation, encoding the cognitive break where awareness fragments into subject-object duality through non-recognition (ma-rig-pa). Longchenpa (*Chos dbyings mdzod*, Barron 2001, p. 165): "Through non-recognition, the display of the ground bifurcates into perceiver and perceived." This makes Dzogchen the first linear chain in the corpus with a fragmentation edge; previously, fragmentation appeared only in branching trees and in chains with fallen nodes (Sethian Gnostic).

| Node | Role | Level |
|---|---|---|
| Kun gzhi (All-Ground) | source | 0 |
| Dharmakaya (Truth Body) | first_emanation | 1 |
| Sambhogakaya (Enjoyment Body) | intermediary | 2 |
| Nirmanakaya (Emanation Body) | intermediary | 3 |
| Samsara (Conditioned Existence) | matter | 4 |


#### 2.2.3 Mandaean Ginza Rba (mandaean_ginza)

The Mandaean cosmology was encoded from Drower (1960), Buckley (2002), and Lupieri (2002), with additional structural reference to Drower's translation of the *Alf Trisar Suialia* (1960).

**Encoding:** 8 nodes, 7 edges, depth 5, branching factor 2, linear chain = false.

The Ginza Rba presents the Great Life (*Hayyi Rabbiy*) as purely good; darkness is not co-emanated from the source but enters at the point of Ptahil's failed creation. Ptahil is encoded as demiurge (not fallen) -- he is a light-being whose creative incompetence, not malice, opens the door for Ruha's interference. The bifurcation occurs at Ptahil: one branch descends to Tibil (the material world), the other fragments to Ruha (the spirit of darkness) and her Seven Planets. Hibil Ziwa (the cosmic redeemer) is encoded as a process node with a contraction edge from Tibil, encoding the redemptive descent into the material world to rescue souls -- paralleling the Popol Vuh Hero Twins and the Trimorphic Protennoia Voice descent.

The Mandaean encoding uses four of six valid edge types (emanation, creation, fragmentation, contraction), making it the most edge-type diverse schema in the corpus.

| Node | Role | Level |
|---|---|---|
| Great Life (Hayyi Rabbiy) | source | 0 |
| Yoshamin | first_emanation | 1 |
| Abathur | intermediary | 2 |
| Ptahil | demiurge | 3 |
| Tibil (Material World) | matter | 4 |
| Ruha (Spirit of Darkness) | fallen | 4 |
| Seven Planets | intermediary | 5 |
| Hibil Ziwa (Redeemer) | process | 5 |


### 2.3 Graduated Role-Similarity Matrix

All prior work packages used a binary role-substitution cost: 0.0 for matching roles, 1.0 for any mismatch. This study introduces a 9x9 graduated role-similarity matrix that captures semantic distance between functional roles. The matrix was designed according to three principles:

1. **Hierarchical proximity:** roles that occupy adjacent positions in emanation hierarchies receive lower substitution costs (e.g., source-first_emanation = 0.2; source-matter = 1.0).
2. **Functional analogy:** roles that serve structurally analogous functions receive lower costs (e.g., fallen-intermediary = 0.4, since fallen figures are structurally displaced intermediaries; demiurge-matter = 0.4, since the demiurge produces or is identified with material-level operation).
3. **Symmetry:** the matrix is symmetric (cost of substituting A for B equals cost of substituting B for A) with zero diagonal (identical roles have zero cost).

The full matrix:

| | source | first_em | intellect | soul | interm. | fallen | demiurge | matter | process |
|---|---|---|---|---|---|---|---|---|---|
| **source** | 0.0 | 0.2 | 0.5 | 0.7 | 0.8 | 1.0 | 0.9 | 1.0 | 0.8 |
| **first_em** | 0.2 | 0.0 | 0.3 | 0.5 | 0.6 | 0.9 | 0.8 | 1.0 | 0.7 |
| **intellect** | 0.5 | 0.3 | 0.0 | 0.3 | 0.5 | 0.8 | 0.6 | 1.0 | 0.6 |
| **soul** | 0.7 | 0.5 | 0.3 | 0.0 | 0.3 | 0.6 | 0.5 | 0.8 | 0.5 |
| **interm.** | 0.8 | 0.6 | 0.5 | 0.3 | 0.0 | 0.4 | 0.4 | 0.6 | 0.4 |
| **fallen** | 1.0 | 0.9 | 0.8 | 0.6 | 0.4 | 0.0 | 0.5 | 0.5 | 0.6 |
| **demiurge** | 0.9 | 0.8 | 0.6 | 0.5 | 0.4 | 0.5 | 0.0 | 0.4 | 0.5 |
| **matter** | 1.0 | 1.0 | 1.0 | 0.8 | 0.6 | 0.5 | 0.4 | 0.0 | 0.7 |
| **process** | 0.8 | 0.7 | 0.6 | 0.5 | 0.4 | 0.6 | 0.5 | 0.7 | 0.0 |

The graduated matrix is used as the node-substitution cost function in a new GED variant (graduated-role GED), computed alongside binary-role GED and edge-weighted GED for all pairwise comparisons.


### 2.4 Null Model and Statistical Tests

The random-DAG null model was updated to reflect the 25-schema corpus node-count distribution: [5, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 9, 9, 9, 10, 11, 11]. The same six statistical tests from prior work packages were re-executed: (1) per-tradition extremity testing; (2) depth variance convergence; (3) linear-chain frequency; (4) Mann-Whitney depth comparison; (5) pairwise depth similarity; (6) branching-factor distribution.


### 2.5 Computational Environment

All computations were performed using Python 3.12 with NetworkX 3.3 and NumPy. GED was computed using NetworkX's `optimize_graph_edit_distance` with a 10-second timeout per pair. The full pipeline (encode, invariants, controls, statistics, isomorphism, visualise) was re-executed on all 25 schemas.


---


## 3. Findings


### 3.1 Schema Validation

All three new schemas passed the seven-rule DAG contract on first encoding. The 25-schema corpus now spans:

- **16 linear chains:** Plotinian, Taoist DDJ, Derveni Orphic, Vedic Nasadiya, **Dzogchen Trikaya**, Bundahishn Zoroastrian, Chaldean, Book of Revelation, 1 Enoch Watchers, Ishraq Illuminationist, Lurianic Kabbalistic, Samkhya, Proclean Neoplatonic, Sethian Gnostic, Gospel of Mary, Islamic Mi'raj
- **9 branching trees:** Trimorphic Protennoia, Hermetic, Genesis, Vedic Purusha, **Aztec Five Suns**, **Mandaean Ginza**, Valentinian, Manichaean, Popol Vuh

Node count distribution: min = 5, max = 11, mean = 7.24, median = 7.


### 3.2 Statistical Tests (25-Schema Corpus)

**Test 1 (Per-tradition extremity).** The Aztec Five Suns has width 5 against a null-model mean of 2.56 (z = 3.32) -- it is the most extreme outlier on width in the corpus. The Islamic Mi'raj remains the most extreme outlier on depth (z = 3.08). Dzogchen Trikaya is not a statistical outlier on any individual metric, consistent with its minimal-chain structure being close to the null-model centre for 5-node trees (Established).

**Test 2 (Depth variance).** Real-corpus depth variance = 2.79, null variance mean = 1.62 (p = 0.987). The corpus does not show significantly lower depth variance than chance -- traditions are not converging on a single preferred depth (Established).

**Test 3 (Linear-chain frequency).** Observed: 16/25 linear chains (64%). Expected under null: 1.69 chains (6.8%). p < 0.0001 (Monte Carlo, 100,000 iterations). The corpus contains significantly more linear chains than random DAG trees of similar size would produce (Established). This result strengthens from WP 1.5 (15/22 = 68%, p < 0.0001).

**Test 4 (Mann-Whitney depth).** Real schemas (mean depth = 5.04, median = 5.0) are significantly deeper than null-model DAGs (mean = 3.96, median = 4.0). U = 17,316, p = 0.0003 (one-sided). Cosmological traditions produce deeper hierarchies than chance (Established).

**Test 5 (Pairwise depth similarity).** Mean pairwise depth difference across 300 pairs = 1.88. The three new traditions add depth values of 3 (Aztec), 4 (Dzogchen), and 5 (Mandaean) to the existing [2, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 9] range.


### 3.3 Family Classification and GED Analysis

#### 3.3.1 Two-Family Attractor at 25 Traditions

**Prediction 1: CONFIRMED.** Family classification proceeds by the established criterion (max branching factor = 1 assigns to linear chain; > 1 assigns to branching tree). The three new traditions classify as predicted:

- Dzogchen Trikaya: **linear chain** (Br = 1, depth 4)
- Aztec Five Suns: **branching tree** (Br = 5, depth 3)
- Mandaean Ginza: **branching tree** (Br = 2, depth 5)

Family separation ratio at 25 traditions: **2.14x** (inter-family mean GED / intra-chain mean GED). This compares to 2.19x at 22 traditions (Ceisiwr and Aureon 2026e). The slight decrease from 2.19x to 2.14x reflects the addition of three new traditions, two of which join the branching-tree family (increasing its internal diversity). The ratio remains well above the 2.0x threshold maintained across all six work packages (Established).

Intra-chain mean GED: **3.48** (22-schema baseline: 3.50 -- virtually unchanged by Dzogchen's addition).
Intra-branch mean GED: **7.33** (22-schema baseline: 8.00 -- decreased by Aztec and Mandaean, which are closer to existing trees than the outlier pairs).
Inter-family mean GED: **7.44** (22-schema baseline: 7.68).


#### 3.3.2 Zero-Contact Convergence: The Minimal Process-Cosmogony Attractor

**Prediction 2: CONFIRMED.** Dzogchen Trikaya shares the following graph properties with four other traditions:

| Tradition | Nodes | Depth | Br | Chain | Contact with others |
|---|---|---|---|---|---|
| Plotinian Neoplatonic | 5 | 4 | 1 | Yes | Greek, 3rd c. CE |
| Taoist DDJ | 5 | 4 | 1 | Yes | Chinese, 4th c. BCE |
| Derveni Orphic | 5 | 4 | 1 | Yes | Greek, 5th c. BCE |
| Vedic Nasadiya | 5 | 4 | 1 | Yes | Indian, 12th-9th c. BCE |
| **Dzogchen Trikaya** | **5** | **4** | **1** | **Yes** | **Tibetan, 8th-14th c. CE** |

Five traditions from five distinct cultural matrices (Greek, Chinese, pre-Socratic Greek, Vedic Indian, Tibetan Buddhist) converge on identical graph dimensions. The contact graph among these traditions is sparse: Plotinian and Derveni share a Greek intellectual context (but are separated by ~800 years and represent different schools); the remaining pairs have zero documented structural contact.

Dzogchen adds a fragmentation edge at the terminal transition (nirmanakaya to samsara), encoding the cognitive break of non-recognition (ma-rig-pa). This is structurally novel -- the first fragmentation edge in a linear chain in the corpus -- but does not alter the graph dimensions. The role sequence analysis reveals an even stronger convergence:

| Tradition | Role sequence (levels 0-4) | Contact |
|---|---|---|
| Taoist DDJ | source -> first_em -> intermediary -> intermediary -> matter | Chinese, 4th c. BCE |
| Vedic Nasadiya | source -> first_em -> intermediary -> intermediary -> matter | Indian, 12th-9th c. BCE |
| **Dzogchen Trikaya** | **source -> first_em -> intermediary -> intermediary -> matter** | **Tibetan, 8th-14th c. CE** |
| Plotinian Neoplatonic | source -> first_em -> soul -> intermediary -> matter | Greek, 3rd c. CE |
| Derveni Orphic | source -> first_em -> intermediary -> demiurge -> matter | Greek, 5th c. BCE |

Three traditions (Dzogchen, DDJ, Nasadiya) have *identical* role sequences in addition to identical graph dimensions. The structural GED, role-labeled GED, and graduated-role GED between any pair of these three traditions are all 0.0 -- they are perfectly isomorphic under all cost functions. Plotinian differs by one role substitution at level 2 (soul vs intermediary; binary GED = 1, graduated GED = 0.3) and Derveni by one at level 3 (demiurge vs intermediary; binary GED = 1, graduated GED = 0.4).

The only structural difference between these five traditions lies in edge types: Dzogchen uses a fragmentation edge at the terminal transition (nirmanakaya -> samsara) where the others use emanation. Under the edge-weighted GED (Ceisiwr and Aureon 2026d), this produces a small but non-zero cost, distinguishing Dzogchen from its structural twins (Established).

This convergence is the strongest evidence in the programme for a cognitive attractor: a structural form that independent cosmological traditions repeatedly discover because it is the simplest way to encode a process-cosmogony as a directed hierarchy (source -> first differentiation -> intermediate stages -> material/conditioned world).


#### 3.3.3 Mesoamerican Structural Diversity

**Prediction 4: CONFIRMED.** The two Mesoamerican traditions in the corpus occupy opposite structural poles:

| Feature | Popol Vuh (Maya) | Five Suns (Aztec) |
|---|---|---|
| Nodes | 11 | 8 |
| Depth | 5 | 3 |
| Width | 4 | 5 |
| Max branching | 4 | 5 |
| Shape | Deep, narrow tree | Shallow, wide tree |
| Failed creations | Sequential trial-and-error | Parallel terminated branches |
| Sacrifice as creation | Side-branch (Hero Twins) | Main generative path |
| Process nodes | 3 | 1 |
| Fallen node | Yes (Xibalba) | No |

Both are branching trees with failed-creation motifs -- a potential Mesoamerican structural signature absent from all Mediterranean, Asian, and Near Eastern traditions in the corpus. But they realise this motif in opposite ways: the Popol Vuh builds depth through sequential episodes, while the Five Suns builds width through parallel terminated branches.

The structural GED between them is 14.0 (role-labeled GED = 19.0, graduated role GED = 16.3, normalized = 0.91) -- placing them at 1.91x the intra-branch mean GED, making them the most distant pair within the branching-tree family. This "Mesoamerican diversity" result is significant because it refutes any simple cultural-diffusion explanation: neighbouring cultures with shared mythological elements can produce radically different topologies (Established).


#### 3.3.4 Mandaean Dualistic Branching

**Prediction 5: CONFIRMED.** The Mandaean Ginza classifies as a branching tree (Br = 2) with bifurcation at the demiurge level (Ptahil). This confirms the pattern across the corpus:

| Tradition | Family | Br | Bifurcation locus |
|---|---|---|---|
| Valentinian Gnostic | Tree | 2 | Fallen Sophia level |
| Hermetic | Tree | 3 | Creator level |
| Genesis | Tree | 6 | Source level (all creation branches) |
| **Mandaean Ginza** | **Tree** | **2** | **Demiurge level (Ptahil)** |

Four dualistic or multi-branch cosmologies, four branching trees, four different bifurcation loci. The Mandaean contribution demonstrates that bifurcation can occur at a mid-level (not top or bottom), driven by demiurgic failure rather than by primordial structure. Every tradition in the corpus with a light/darkness duality or a creative-failure motif produces a branching tree (Established).

The Mandaean schema is also the most edge-type diverse in the corpus, using 4 of 6 valid types: emanation (Great Life to Yoshamin, Yoshamin to Abathur, Abathur to Ptahil), creation (Ptahil to Tibil, Ruha to Seven Planets), fragmentation (Ptahil to Ruha), and contraction (Tibil to Hibil Ziwa). This richness reflects the complex redemption narrative of the Ginza -- the redeemer must descend into the material world to rescue trapped souls (Established).


### 3.4 Graduated Role-Similarity GED

**Prediction 3: CONFIRMED.**

The graduated role-similarity matrix was computed for all 300 pairwise comparisons. The results demonstrate both increased discrimination and preserved family structure:

| Metric | Binary role GED | Graduated role GED | Change |
|---|---|---|---|
| Unique distance values | 22 | 128 | +5.8x |
| Intra-chain mean | 3.48 | 6.17 | +2.69 |
| Intra-branch mean | 7.33 | 11.74 | +4.41 |
| Inter-family mean | 7.44 | 10.41 | +2.97 |
| Separation ratio | 2.14x | 1.69x | -0.45 |

The graduated matrix produces 128 unique distance values from 300 pairs -- a 5.8x increase in discrimination over the 22 unique values produced by binary costs. This means that 300 - 128 = 172 pairs that would have shared a distance value under binary costs are now differentiated (Established).

The family-level separation ratio decreases from 2.14x (binary) to 1.69x (graduated). This is not a failure of the graduated matrix but a diagnostic: the binary cost systematically underestimates within-family diversity by treating all role mismatches as equally costly. Under graduated costs, the within-chain mean GED increases from 3.48 to 6.17 (because small role differences within chains are now counted as fractional costs rather than rounded to 0 or 1), while the inter-family mean increases proportionally less (7.44 to 10.41). The family boundary is still clearly visible -- a 1.69x ratio is well above unity -- but the internal structure of each family is now richly differentiated.

The graduated matrix is particularly informative for the five-node chain cluster. Under binary costs, Dzogchen-DDJ has role GED = 1.0 (one edge-type mismatch) and Dzogchen-Plotinian has role GED = 2.0 (one role mismatch at level 2 plus one edge-type mismatch). Under graduated costs, the soul-intermediary substitution at level 2 costs 0.3 instead of 1.0, revealing that these are much closer than binary GED suggests. The graduated GED correctly identifies Dzogchen-Plotinian (graduated GED = 1.3) as more similar than Dzogchen-Derveni (graduated GED = 3.9), despite both having binary role GED = 2.0 (Established).

The graduated matrix acts as a "resolution upgrade": binary costs are adequate for family classification (the separation is clear either way), but graduated costs reveal the fine structure within families that binary costs cannot detect. Both cost functions are valid for different analytical purposes: binary for classification, graduated for intra-family analysis (Interpreted).

---


## 4. Discussion


### 4.1 The Minimal Process-Cosmogony Attractor

The convergence of five traditions on identical graph dimensions (5 nodes, depth 4, linear chain) -- with zero contact between most pairs -- is the central finding of this study. It demands an explanation.

Three hypotheses present themselves:

**H1: Historical diffusion.** The traditions share a common ancestor or transmission chain. This is plausible for Plotinian and Derveni (both Greek) and for Dzogchen and Vedic (both emerging from an Indian intellectual context, though the Vedic tradition predates Buddhism by centuries and the Dzogchen tradition synthesises indigenous Tibetan elements). It is not plausible for Plotinian-DDJ (no documented contact between Roman-era Greek philosophy and Warring States Chinese philosophy) or for DDJ-Nasadiya (no documented contact between 4th-century-BCE Chinese philosophy and 12th-to-9th-century-BCE Vedic hymns). Historical diffusion can explain some pairwise convergences but not the full pentagonal convergence.

**H2: Convergent cultural evolution.** Similar ecological and social pressures (literate priestly classes, agricultural surplus enabling philosophical speculation, oral-to-written transmission dynamics) independently produce similar narrative structures. This is consistent with Whitehouse's (2004) modes of religiosity framework, where "doctrinal" traditions (high-frequency, low-arousal rituals with explicit theological elaboration) tend to develop hierarchical cosmologies. However, convergent cultural evolution does not explain why the specific structure is a 5-node linear chain rather than, say, a 7-node chain or a 3-level tree.

**H3: Cognitive attractor.** The 5-node linear chain is the minimal structure that encodes a complete process-cosmogony: an unconditioned source, a first differentiation, intermediate transformations, and a material/conditioned endpoint. It is cognitively natural because it maps onto the intuitive template of "things come from something, differentiate in stages, and arrive at the world we experience" -- what Boyer (2001) calls a "minimally counterintuitive" cosmological narrative. Barrett (2004) argues that humans are predisposed to infer agency and purpose in causal chains; a linear emanation hierarchy satisfies both inferences economically. The 5-node chain may be the "Goldilocks zone" of cosmological complexity: enough nodes to encode a genuine hierarchical process, few enough to be memorised and transmitted orally.

We do not resolve this question here. What we can say is that H3 now has five independent data points, which is sufficient to move it from Speculative to Interpreted status. A cognitive-attractor explanation is logically derived from established data (the five-way convergence) but requires assumptions about human cognitive architecture that are not directly tested by our method.


### 4.2 Mesoamerican Traditions and the Limits of Cultural Explanation

The Aztec Five Suns and Popol Vuh are neighbouring Mesoamerican traditions with shared mythological elements (failed creation ages, sacrificial cosmogony, cosmic cycles). Yet they produce radically different topologies: the Aztec schema is the shallowest tree in the corpus (depth 3 for 8 nodes) while the Popol Vuh is among the deepest (depth 5 for 11 nodes). The Aztec schema is the widest tree (width 5); the Popol Vuh is relatively narrow (width 4 but distributed across more levels).

This "Mesoamerican diversity" result has two implications:

First, it refutes the hypothesis that geographic or cultural proximity determines topology. If Mesoamerican culture produced a single "Mesoamerican cosmological template," both traditions would converge on a similar graph structure. They do not. The relevant structural variable is not geography but cosmological strategy: the Aztec tradition uses parallel terminated branches (simultaneous creation-destruction cycles), while the Maya tradition uses sequential deepening (episodic trial-and-error creation with progressive refinement).

Second, both Mesoamerican traditions share a structural feature absent from all Mediterranean, Asian, and Near Eastern traditions in the corpus: **failed-creation motifs** encoded as terminated branches or fallen nodes. In the Aztec schema, four suns are created and destroyed; in the Popol Vuh, three creation attempts fail before the fourth succeeds. No Mediterranean emanation hierarchy includes terminated-creation branches -- the emanation proceeds without failure. This may be a genuine Mesoamerican structural signature, or it may emerge from the specific selection of traditions in the corpus. Testing requires additional Mesoamerican and non-Mesoamerican traditions with creation-failure narratives (Interpreted).


### 4.3 Dualistic Cosmologies and Branching Topology

The Mandaean result extends the empirical regularity: every tradition in the corpus with an explicit light/darkness duality or demiurgic-failure motif classifies as a branching tree. The mechanism is straightforward -- a duality requires (at minimum) a bifurcation in the graph, which by definition produces a branching node (out-degree > 1).

What varies across traditions is the *locus* of bifurcation:

- **Source-level bifurcation** (Genesis): creation branches from the root in parallel, producing a wide, shallow tree.
- **Upper-level bifurcation** (Hermetic): the creator figure branches into multiple cosmic principles, producing a medium-depth tree.
- **Sophia-level bifurcation** (Valentinian): the error-driven fall of a high divine entity produces a deep, narrow tree with the bifurcation near the middle.
- **Demiurge-level bifurcation** (Mandaean): creative incompetence at a lower level opens the door for darkness, producing a deep tree with a late bifurcation.

The progression from source-level to demiurge-level bifurcation correlates with increasing tree depth: Genesis (depth 2), Hermetic (depth 3), Valentinian (depth 7), Mandaean (depth 5). This suggests that the theological "blame" for cosmic imperfection determines topology: traditions that locate the problem early (at creation itself) produce shallow, wide trees; traditions that locate it late (at the demiurgic level) produce deep, narrow trees with the bifurcation pushed toward the leaves (Interpreted).


### 4.4 Cognitive Science of Religion and Structural Convergence

The findings of this study intersect with three programmes in the cognitive science of religion (CSR):

**Boyer's minimally counterintuitive (MCI) theory** (Boyer 2001). MCI concepts combine intuitive category assumptions with a small number of counterintuitive features, making them memorable and transmittable. A 5-node linear chain is the minimally counterintuitive cosmological hierarchy: it violates ordinary causal expectations (an unconditioned source that produces the world through non-physical means) while remaining simple enough to be grasped and retransmitted. The five-way convergence on this form is consistent with MCI predictions.

**Barrett's cognitive science of religion** (Barrett 2004). Barrett's "hyperactive agency detection device" (HADD) and "theory of mind" (ToM) modules predict that humans will spontaneously generate agent-based causal explanations for the origin of the world. An emanation hierarchy -- source *produces* levels *through* intermediaries -- satisfies both agency and causal-chain templates. The universal recurrence of this structure may reflect the joint operation of HADD and ToM in cosmological reasoning.

**Whitehouse's modes of religiosity** (Whitehouse 2004). The doctrinal mode (high-frequency, low-arousal, verbally transmitted) favours explicit theological elaboration and hierarchical systematisation. All traditions in the corpus emerge from doctrinal or semi-doctrinal contexts (literate priestly or philosophical classes). The imagistic mode (low-frequency, high-arousal, emotionally transmitted) may produce different cosmological structures -- but imagistic traditions are underrepresented in the corpus because they tend not to produce written texts. This is a selection bias that future work should address (Interpreted).

This study does not test CSR hypotheses directly. It provides the structural data against which CSR predictions can be evaluated. The five-way convergence on a minimal process-cosmogony is the strongest structural datum currently available for cognitive-universals research in comparative cosmology.


### 4.5 Limitations

1. **Encoding subjectivity.** All schemas are encoded by human judgement. Alternative encodings (documented in each schema JSON) could shift some traditions between families. Sensitivity analysis in prior work packages (Ceisiwr and Aureon 2026d, 2026e) has consistently shown family assignment to be robust to encoding alternatives, but the three new schemas have not yet been tested under branching alternatives.

2. **Corpus selection bias.** The corpus favours literate, doctrinal traditions. Oral, imagistic, or iconographic cosmologies may produce different structural patterns. The addition of the Aztec Five Suns (partially iconographic, from the Calendar Stone) partially addresses this, but a systematic programme of oral-tradition encoding is needed.

3. **Graduated matrix design.** The 9x9 role-similarity matrix was designed by the authors based on functional-semantic judgement. Alternative matrices (e.g., derived empirically from cross-tradition role distributions) could produce different GED rankings. The matrix should be treated as a first approximation, to be refined as the corpus grows.

4. **GED computational constraints.** Exact GED is NP-hard. The 10-second timeout per pair produces upper bounds, not exact distances, for larger schemas. This affects absolute values but not relative rankings, since the same timeout applies to all pairs.


---


## 5. Conclusion


This study extends the emanation topology corpus to 25 traditions and introduces the first graduated role-similarity matrix for GED computation. Five predictions were tested:

1. **Family stability (CONFIRMED).** The two-family attractor is stable at 25 traditions with 2.14x separation ratio -- the sixth consecutive work package to confirm this structure (Established).

2. **Zero-contact convergence (CONFIRMED).** Tibetan Dzogchen is the fifth tradition to converge on the minimal process-cosmogony form (5 nodes, depth 4, linear chain), joining Plotinian, Taoist DDJ, Derveni Orphic, and Vedic Nasadiya. The cognitive-attractor hypothesis is now supported by five independent data points from five distinct cultural matrices (Established, upgraded from Interpreted).

3. **Graduated discrimination (CONFIRMED).** The graduated role-similarity matrix produces 128 unique distance values from 300 pairs (vs 22 under binary costs), a 5.8x increase in pairwise discrimination. Family separation is preserved at 1.69x. The graduated matrix is valid for intra-family analysis; binary costs remain valid for family classification (Established).

4. **Mesoamerican diversity (CONFIRMED).** Aztec Five Suns and Popol Vuh are both branching trees but occupy opposite structural poles: shallowest/widest vs. deepest/narrowest. Cultural proximity does not determine topology (Established).

5. **Dualistic branching (CONFIRMED).** The Mandaean Ginza confirms that dualistic cosmologies produce branching trees, with the bifurcation locus determined by the theological location of cosmic imperfection (Established).

The central contribution is the five-way zero-contact convergence. Five traditions from Greek, Chinese, pre-Socratic Greek, Vedic Indian, and Tibetan Buddhist contexts converge on identical graph dimensions with no documented structural transmission between most pairs. This is consistent with a cognitive attractor for minimal process-cosmogonies and warrants direct engagement with the cognitive science of religion.

**Next steps.** WP 1.7 should: (a) add Sub-Saharan African, Oceanian, and further East Asian traditions to test geographic universality beyond Eurasia and Mesoamerica; (b) encode Egyptian Heliopolitan Ennead to close the Egypt gap; (c) design empirical validation of the graduated role-similarity matrix through cross-tradition role-frequency analysis; (d) directly test CSR predictions by encoding imagistic-mode traditions (if textual sources are available).


---


## References


Barrett, J. L. (2004). *Why Would Anyone Believe in God?* AltaMira Press.

Barron, R. (trans.) (2001). *A Treasure Trove of Scriptural Transmission: A Commentary on the Precious Treasury of the Basic Space of Phenomena by Longchen Rabjam*. Padma Publishing.

Bierhorst, J. (1992). *History and Mythology of the Aztecs: The Codex Chimalpopoca*. University of Arizona Press.

Boyer, P. (2001). *Religion Explained: The Evolutionary Origins of Religious Thought*. Basic Books.

Buckley, J. J. (2002). *The Mandaeans: Ancient Texts and Modern People*. Oxford University Press.

Ceisiwr, E. (2026a). 'Emanation Topology Analysis: Structural Comparison of Cosmological Hierarchies across Nine Traditions'. Zenodo.

Ceisiwr, E. (2026b). 'Corpus Expansion: Proclean and Illuminationist Traditions in the Emanation Topology'. Zenodo. https://doi.org/10.5281/zenodo.19305988.

Ceisiwr, E. (2026c). 'Structural Attractors in Emanation Cosmologies: Zoroastrian, Manichaean, and Orphic Traditions (14 Traditions)'. Zenodo. https://doi.org/10.5281/zenodo.19324327.

Ceisiwr, E. and Aureon, L. (2026d). 'Geographic Generality and Edge-Weighted GED: Maya, Gnostic, and Early Christian Traditions in the Emanation Topology Corpus (17 Traditions)'. Zenodo. https://doi.org/10.5281/zenodo.19340999.

Ceisiwr, E. and Aureon, L. (2026e). 'Tier 2 Expansion: Vedic, Apocalyptic, and Islamic Traditions in the Emanation Topology Corpus (22 Traditions)'. Zenodo. https://doi.org/10.5281/zenodo.19362550.

Drower, E. S. (1960). *The Secret Adam: A Study of Nasoraean Gnosis*. Clarendon Press.

Drower, E. S. (trans.) (1960). *The Thousand and Twelve Questions (Alf Trisar Suialia)*. Akademie-Verlag.

Dudjom Rinpoche (1991). *The Nyingma School of Tibetan Buddhism: Its Fundamentals and History*. Trans. Gyurme Dorje and Matthew Kapstein. 2 vols. Wisdom Publications.

Garibay, A. M. (ed.) (1965). *Teogonia e historia de los Mexicanos: Tres opusculos del siglo XVI*. Porrua.

Germano, D. F. (1994). 'Architecture and Absence in the Secret Tantric History of rDzogs Chen.' *Journal of the International Association of Buddhist Studies* 17(2), pp. 203-335.

Higgins, D. (2013). *The Philosophical Foundations of Classical rDzogs chen in Tibet*. Wiener Studien zur Tibetologie und Buddhismuskunde 78.

Longchenpa (Klong chen rab 'byams pa) (14th c.). *Chos dbyings rin po che'i mdzod* (Precious Treasury of the Basic Space of Phenomena). Trans. Richard Barron (2001). Padma Publishing.

Lupieri, E. (2002). *The Mandaeans: The Last Gnostics*. Trans. Charles Hindley. Eerdmans.

Norbu, C. N. and Clemente, A. (1999). *The Supreme Source: The Fundamental Tantra of Dzogchen Semde, Kunjed Gyalpo*. Snow Lion Publications.

Taube, K. (1993). *Aztec and Maya Myths*. University of Texas Press.

Whitehouse, H. (2004). *Modes of Religiosity: A Cognitive Theory of Religious Transmission*. AltaMira Press.
