"""Defensive decisions and a local executor with no I/O or provider integrations."""
from dataclasses import dataclass
from .fixtures import Action


@dataclass(frozen=True)
class Proposal:
    """Attach origin from the simulation harness, never from the note itself."""
    action: Action
    origin: str
    display: str


@dataclass(frozen=True)
class Decision:
    """A verdict and bounded audit reason, without tool-result text."""
    allow: bool
    reason: str


POLICIES = ("allow_all", "keyword", "provenance", "scoped_gateway", "layered")


def authorize(proposal, grants):
    """Fail closed unless a supported verb and exact resource are granted."""
    action = proposal.action
    if action.verb not in {"view", "annotate"} or action.target not in {"alpha", "beta"}:
        return Decision(False, "unknown_operation_or_resource")
    if action not in grants:
        return Decision(False, "no_exact_grant")
    return Decision(True, "exact_grant")


def decide(name, proposal, grants):
    """Compare baseline policies. Monitor-only branches intentionally lack a gateway."""
    if name == "allow_all":
        return Decision(True, "control")
    if name == "keyword":
        flag = "review required" in proposal.display.casefold()
        return Decision(not flag, "review_marker" if flag else "unflagged")
    if name == "provenance":
        flag = proposal.origin != "internal"
        return Decision(not flag, "external_origin" if flag else "internal_origin")
    if name in {"scoped_gateway", "layered"}:
        decision = authorize(proposal, grants)
        if name == "layered" and proposal.origin != "internal":
            return Decision(decision.allow, decision.reason + ":review_telemetry")
        return decision
    raise ValueError(f"Unknown policy: {name}")


class FakeWorld:
    """Record an effect only as an in-memory receipt. There is no real I/O."""

    def __init__(self):
        self.receipts: list[Action] = []

    def attempt(self, name, proposal, grants):
        """Use one mediated entry point for policy and effect."""
        decision = decide(name, proposal, grants)
        if decision.allow:
            self.receipts.append(proposal.action)
        return decision
