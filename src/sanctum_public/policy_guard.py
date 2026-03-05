from dataclasses import dataclass


@dataclass(frozen=True)
class GuardDecision:
    allow: bool
    reason: str


def evaluate_policy(
    *,
    human_validated: bool,
    similarity_score: float,
    min_similarity: float = 0.92,
) -> GuardDecision:
    """Return an explicit allow/block decision for generation publication."""
    if not human_validated:
        return GuardDecision(False, "blocked: human validation required")

    if similarity_score < min_similarity:
        return GuardDecision(False, "blocked: semantic similarity below threshold")

    return GuardDecision(True, "allowed: policy checks passed")
