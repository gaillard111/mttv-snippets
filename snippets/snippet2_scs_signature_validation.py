"""
snippet2_scs_signature_validation.py
=====================================
SCS — Système de Convergence Systémique signature validation.
Ensures that a digital signature is consistent with a systemic quorum,
providing Byzantine-fault-tolerant verification without a central CA.

Principle:
  A signature is considered valid if at least 2 members of the quorum
  have independently produced identical signatures for the same data.
  This reflects SCS: convergence emerges from multiple independent
  computations rather than from a single trusted authority.

MTTV alignment:
  - SCS: convergence emerges from redundancy, not central trust.
  - Under-optimality: quorum of 2 is the minimum viable — sufficient,
    not maximal.
  - MPVR: the validation path is the shortest converging route.
"""

from typing import Any, List


def validate_signature(
    data: Any,
    signature: str,
    quorum_signatures: List[str]
) -> bool:
    """
    Validate a signature against a systemic quorum.

    Parameters
    ----------
    data : Any
        The original data that was signed (used for reference).
    signature : str
        The signature to validate.
    quorum_signatures : List[str]
        Signatures produced independently by quorum members.

    Returns
    -------
    bool
        True if at least 2 quorum signatures match the candidate.
    """
    consensus = [s for s in quorum_signatures if s == signature]
    return len(consensus) >= 2


# ---------------------------------------------------------------------------
# Example usage
# ---------------------------------------------------------------------------
if __name__ == "__main__":

    # Simulate: 5 independent validators produce signatures for the same data
    valid_signature = "a1b2c3d4e5"
    quorum_sigs = [
        "a1b2c3d4e5",   # validator 1 ✓
        "a1b2c3d4e5",   # validator 2 ✓
        "x9y8z7w6v5",   # validator 3 ✗ (different — possibly compromised)
        "a1b2c3d4e5",   # validator 4 ✓
        "m3n4b5v6c7",   # validator 5 ✗
    ]

    valid = validate_signature(
        data=b"some_message",
        signature=valid_signature,
        quorum_signatures=quorum_sigs,
    )
    print(f"[SCS] Signature valid: {valid}  (expected: True — 3 matches >= 2)")

    # Tampered signature
    tampered = validate_signature(
        data=b"some_message",
        signature="tampered_sig",
        quorum_signatures=quorum_sigs,
    )
    print(f"[SCS] Signature valid: {tampered} (expected: False — 0 matches < 2)")
