"""Unit tests for Module 06 LATS UCT and ADaPT controller."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve().parents[1] / "examples" / "planning_tree_lab.py"
_SPEC = importlib.util.spec_from_file_location("planning_tree_lab", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestPlanningTreeLab(unittest.TestCase):
    def test_uct_prefers_under_visited_child(self) -> None:
        root = _MOD.TreeNode("root", visits=10, total_value=7.0)
        c_a = _MOD.TreeNode("A", parent=root, visits=8, total_value=6.4)
        c_b = _MOD.TreeNode("B", parent=root, visits=2, total_value=1.1)
        self.assertGreater(_MOD.uct_score(root, c_b), _MOD.uct_score(root, c_a))

    def test_backpropagate_updates_ancestors(self) -> None:
        root = _MOD.TreeNode("root")
        child = _MOD.TreeNode("c", parent=root)
        _MOD.backpropagate(child, 1.0)
        self.assertEqual(root.visits, 1)
        self.assertAlmostEqual(root.mean_value, 1.0)

    def test_adapt_and_decomposition_succeeds(self) -> None:
        ctrl = _MOD.ADaPTController(
            executor=lambda t: t in {"sub1", "sub2"},
            planner=lambda t: ("AND", ["sub1", "sub2"]),
            max_depth=2,
        )
        self.assertTrue(ctrl.solve("complex"))

    def test_adapt_respects_max_depth(self) -> None:
        ctrl = _MOD.ADaPTController(
            executor=lambda t: False,
            planner=lambda t: ("AND", ["sub1"]),
            max_depth=0,
        )
        self.assertFalse(ctrl.solve("complex"))


if __name__ == "__main__":
    unittest.main()
