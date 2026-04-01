"""
role_similarity_matrix.py
WP 1.6 -- Graduated Role-Similarity Matrix for Emanation Topology Analysis

Replaces the binary 0/1 role-substitution cost with a 9x9 graduated similarity
matrix. This is the primary methodological advance of WP 1.6.

Design rationale (from WP 1.6 handoff):
  - source/first_emanation: very close (0.2) — both upper-hierarchy principals
  - source/matter: maximally distant (1.0) — opposite poles of every system
  - fallen/intermediary: close (0.4) — fallen figures are displaced intermediaries
  - demiurge/matter: close (0.4) — demiurge produces or is identified with matter
  - process/intermediary: close (0.4) — process nodes function as mediating events

The matrix is symmetric with zero diagonal. Costs range from 0.0 (identical role)
to 1.0 (maximally dissimilar). The binary baseline is recoverable by passing
matrix=None to role_substitution_cost().

Usage:
    from role_similarity_matrix import role_substitution_cost, ROLE_SIMILARITY_MATRIX
    from role_similarity_matrix import make_graduated_node_subst_cost

    # Graduated cost
    cost = role_substitution_cost("source", "first_emanation")  # 0.2

    # Binary cost (WP 1.5 baseline)
    cost = role_substitution_cost("source", "first_emanation", matrix=None)  # 1.0

    # Node substitution cost function for nx.graph_edit_distance()
    node_fn = make_graduated_node_subst_cost()
    ged = nx.graph_edit_distance(G1, G2, node_subst_cost=node_fn)

Author: Erydir-Ceisiwr / Lumos Aureon / Claude (Kairoz)
Date: 2026-04-01
"""

import numpy as np

# ---------------------------------------------------------------------------
# Role vocabulary (must match encode_schemas.VALID_FUNCTIONAL_ROLES)
# ---------------------------------------------------------------------------

ROLE_ORDER = [
    "source", "first_emanation", "intellect", "soul",
    "intermediary", "fallen", "demiurge", "matter", "process"
]

ROLE_INDEX = {role: i for i, role in enumerate(ROLE_ORDER)}

# ---------------------------------------------------------------------------
# 9x9 Graduated Similarity Matrix
# ---------------------------------------------------------------------------
# Symmetric, zero diagonal. Lower value = more similar.
# Row/column order: source, first_emanation, intellect, soul,
#                   intermediary, fallen, demiurge, matter, process

ROLE_SIMILARITY_MATRIX = np.array([
    # src   fem   int   soul  intr  fall  demi  matt  proc
    [0.0,  0.2,  0.5,  0.7,  0.8,  1.0,  0.9,  1.0,  0.8],  # source
    [0.2,  0.0,  0.3,  0.5,  0.6,  0.9,  0.8,  1.0,  0.7],  # first_emanation
    [0.5,  0.3,  0.0,  0.3,  0.5,  0.8,  0.6,  1.0,  0.6],  # intellect
    [0.7,  0.5,  0.3,  0.0,  0.3,  0.6,  0.5,  0.8,  0.5],  # soul
    [0.8,  0.6,  0.5,  0.3,  0.0,  0.4,  0.4,  0.6,  0.4],  # intermediary
    [1.0,  0.9,  0.8,  0.6,  0.4,  0.0,  0.5,  0.5,  0.6],  # fallen
    [0.9,  0.8,  0.6,  0.5,  0.4,  0.5,  0.0,  0.4,  0.5],  # demiurge
    [1.0,  1.0,  1.0,  0.8,  0.6,  0.5,  0.4,  0.0,  0.7],  # matter
    [0.8,  0.7,  0.6,  0.5,  0.4,  0.6,  0.5,  0.7,  0.0],  # process
], dtype=np.float64)

# Verify symmetry
assert np.allclose(ROLE_SIMILARITY_MATRIX, ROLE_SIMILARITY_MATRIX.T), \
    "Role similarity matrix must be symmetric"
assert np.allclose(np.diag(ROLE_SIMILARITY_MATRIX), 0.0), \
    "Diagonal must be zero"


# ---------------------------------------------------------------------------
# Cost functions
# ---------------------------------------------------------------------------

def role_substitution_cost(role_a: str, role_b: str,
                           matrix: np.ndarray = ROLE_SIMILARITY_MATRIX) -> float:
    """
    Return the substitution cost between two functional roles.

    Parameters
    ----------
    role_a, role_b : str
        Functional roles from VALID_FUNCTIONAL_ROLES.
    matrix : np.ndarray or None
        If None, uses binary cost (0.0 if same, 1.0 if different).
        If provided, looks up the graduated cost from the matrix.

    Returns
    -------
    float
        Cost in [0.0, 1.0].
    """
    if role_a == role_b:
        return 0.0
    if matrix is None:
        return 1.0
    i = ROLE_INDEX.get(role_a)
    j = ROLE_INDEX.get(role_b)
    if i is None or j is None:
        return 1.0  # unknown role = maximum cost
    return float(matrix[i, j])


def make_graduated_node_subst_cost(matrix: np.ndarray = ROLE_SIMILARITY_MATRIX):
    """
    Return a node substitution cost function suitable for
    nx.graph_edit_distance(node_subst_cost=...).

    Parameters
    ----------
    matrix : np.ndarray or None
        The role similarity matrix. None = binary (WP 1.5 baseline).

    Returns
    -------
    callable
        Function(attrs1, attrs2) -> float
    """
    def _cost(attrs1, attrs2):
        r1 = attrs1.get("functional_role", "")
        r2 = attrs2.get("functional_role", "")
        return role_substitution_cost(r1, r2, matrix=matrix)
    return _cost


# ---------------------------------------------------------------------------
# CLI: print the matrix for verification
# ---------------------------------------------------------------------------

def main():
    print()
    print("  WP 1.6 -- Graduated Role-Similarity Matrix")
    print("  " + "-" * 60)
    print()

    # Header
    short = {
        "source": "src", "first_emanation": "fem", "intellect": "int",
        "soul": "soul", "intermediary": "intr", "fallen": "fall",
        "demiurge": "demi", "matter": "matt", "process": "proc",
    }
    header = "  " + " " * 6 + "  ".join(f"{short[r]:>5}" for r in ROLE_ORDER)
    print(header)
    print("  " + "-" * 60)

    for i, role in enumerate(ROLE_ORDER):
        row = f"  {short[role]:<6}"
        for j in range(len(ROLE_ORDER)):
            val = ROLE_SIMILARITY_MATRIX[i, j]
            row += f"  {val:>5.2f}"
        print(row)

    print("  " + "-" * 60)
    print()

    # Verify key relationships
    checks = [
        ("source", "first_emanation", 0.2, "upper-hierarchy adjacency"),
        ("source", "matter", 1.0, "maximal distance"),
        ("fallen", "intermediary", 0.4, "displaced intermediary"),
        ("demiurge", "matter", 0.4, "material-level operation"),
        ("process", "intermediary", 0.4, "mediating function"),
        ("intellect", "soul", 0.3, "Neoplatonic adjacency"),
    ]
    print("  KEY RELATIONSHIP CHECKS")
    print("  " + "-" * 60)
    for r1, r2, expected, reason in checks:
        actual = role_substitution_cost(r1, r2)
        status = "OK" if abs(actual - expected) < 0.001 else "MISMATCH"
        print(f"  [{status}] {r1} <-> {r2}: {actual:.2f} (expected {expected:.2f}) -- {reason}")

    # Binary fallback check
    binary = role_substitution_cost("source", "first_emanation", matrix=None)
    print(f"\n  Binary fallback: source <-> first_emanation = {binary} (expected 1.0)")
    print()


if __name__ == "__main__":
    main()
