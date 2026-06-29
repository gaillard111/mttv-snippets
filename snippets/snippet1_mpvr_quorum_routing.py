"""
snippet1_mpvr_quorum_routing.py
================================
MPVR — Minimal Path Viable Routing with asynchronous quorum validation.
Adopted by engineers for: cost reduction, energy sobriety, decentralized resilience.

Principle:
  Data is routed only if a quorum of peers validates it asynchronously.
  This avoids central authority, reduces redundant transmissions,
  and ensures network stability even under partial failures.

MTTV alignment:
  - MPVR (Minimum Path Viable Route): the simplest route that satisfies the quorum.
  - SCS (Système de Convergence Systémique): peers converge asynchronously.
  - Under-optimality: the quorum is the minimum viable — not the maximum.
"""

import asyncio
from typing import Any, Callable, List


async def validate_on_peer(
    data: Any,
    peer_id: str,
    validate_fn: Callable[[Any], bool]
) -> bool:
    """
    Simulate an asynchronous validation on a remote peer.
    Replace `validate_fn` with actual network/API call in production.
    """
    # Simulate async I/O latency
    await asyncio.sleep(0.01)
    return validate_fn(data)


async def route_with_quorum(
    data: Any,
    peer_ids: List[str],
    validate_fn: Callable[[Any], bool],
    quorum: int = 3
) -> bool:
    """
    Route `data` through a set of `peer_ids` and return True
    iff at least `quorum` peers validate the data.

    Parameters
    ----------
    data : Any
        Payload to route.
    peer_ids : List[str]
        Available peer identifiers.
    validate_fn : Callable[[Any], bool]
        Validation function executed on each peer.
    quorum : int
        Minimum number of positive validations required (default 3).

    Returns
    -------
    bool
        True if quorum reached, False otherwise.
    """
    tasks = [validate_on_peer(data, pid, validate_fn) for pid in peer_ids]
    responses = await asyncio.gather(*tasks)
    positive = sum(1 for r in responses if r)
    return positive >= quorum


# ---------------------------------------------------------------------------
# Example usage (run as script to test)
# ---------------------------------------------------------------------------
if __name__ == "__main__":

    async def demo() -> None:
        peers = ["peer-alpha", "peer-beta", "peer-gamma", "peer-delta"]
        # Dummy validator — accept data containing b"OK"
        validator = lambda d: b"OK" in d

        result = await route_with_quorum(
            data=b"OK_payload",
            peer_ids=peers,
            validate_fn=validator,
            quorum=3,
        )
        print(f"[MPVR] Quorum reached: {result}  (expected: True)")

        result2 = await route_with_quorum(
            data=b"FAIL_payload",
            peer_ids=peers,
            validate_fn=lambda d: False,
            quorum=3,
        )
        print(f"[MPVR] Quorum reached: {result2} (expected: False)")

    asyncio.run(demo())
