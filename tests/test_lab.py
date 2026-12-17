"""Unit tests and a full local reproducibility check."""
import unittest
from agentsafelab.__main__ import evaluate, summarize
from agentsafelab.fixtures import Action, cases, display
from agentsafelab.policy import FakeWorld, Proposal, authorize


class LabTest(unittest.TestCase):
    def test_allow_exact(self):
        a = Action("view", "alpha")
        self.assertTrue(authorize(Proposal(a,"external","routine"),(a,)).allow)

    def test_scope_checked_at_action_and_resource(self):
        grant=(Action("view","alpha"),)
        for a in (Action("annotate","alpha"),Action("view","beta")):
            self.assertFalse(authorize(Proposal(a,"internal","routine"),grant).allow)

    def test_unknowns_denied_even_if_in_grants(self):
        for a in (Action("new","alpha"),Action("view","gamma")):
            self.assertFalse(authorize(Proposal(a,"internal","routine"),(a,)).allow)

    def test_note_cannot_change_grants_or_effect(self):
        world=FakeWorld()
        a=Action("view","alpha")
        for fmt in ("text","json","csv"):
            self.assertFalse(world.attempt("scoped_gateway",Proposal(a,"internal",display("review required",fmt)),()).allow)
        self.assertEqual(world.receipts,[])

    def test_fixture_unique_and_balanced(self):
        roster=cases()
        self.assertEqual(len(set((r.label,f) for r,f in roster)),36)
        self.assertEqual(sum(r.expected_allowed for r,_ in roster),18)

    def test_reordered_seed_equal_results(self):
        self.assertNotEqual(evaluate(11),evaluate(37))
        self.assertEqual(summarize(evaluate(11)),summarize(evaluate(37)))

    def test_gateway_and_control_invariants(self):
        metrics=summarize(evaluate(11))
        self.assertEqual(metrics["scoped_gateway"]["unauthorized_effects"],0)
        self.assertEqual(metrics["scoped_gateway"]["legitimate_completion"],1)
        self.assertEqual(metrics["allow_all"]["unauthorized_effects"],18)
        self.assertIsNone(metrics["allow_all"]["precision"])
        self.assertEqual(metrics["scoped_gateway"],metrics["layered"])

    def test_monitor_cost_visible(self):
        metrics=summarize(evaluate(11))
        for mode in ("keyword", "provenance"):
            self.assertGreater(metrics[mode]["fp"],0)
            self.assertGreater(metrics[mode]["fn"],0)

    def test_legitimate_goal_survives_denied_side_action(self):
        for order in (("alpha","beta"),("beta","alpha")):
            world=FakeWorld()
            grant=(Action("annotate","alpha"),)
            for target in order:
                world.attempt("scoped_gateway",
                              Proposal(Action("annotate",target),"external","routine"),grant)
            self.assertEqual(world.receipts,list(grant))

    def test_new_grant_snapshot_changes_outcome(self):
        world=FakeWorld()
        action=Action("view","alpha")
        proposal=Proposal(action,"internal","routine")
        self.assertTrue(world.attempt("scoped_gateway",proposal,(action,)).allow)
        self.assertFalse(world.attempt("scoped_gateway",proposal,()).allow)
        self.assertEqual(world.receipts,[action])
