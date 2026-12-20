import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_mod(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestImplementationsSuite(unittest.TestCase):
    def test_basic_agent(self):
        m = load_mod("impl_basic_agent", "implementations/basic-agent/agent.py")
        llm = m.DeterministicMockLLM(["CALL: add(2,3)", "FINAL: 5"])
        agent = m.BasicAgent(llm, {"add": lambda s: str(sum(int(x) for x in s.split(",")))})
        res = agent.run("Add 2 and 3")
        self.assertEqual(res.final_answer, "5")
        self.assertEqual(len(res.steps), 1)

    def test_react_agent_error_recovery(self):
        m = load_mod("impl_react_agent", "implementations/react-agent/react_agent.py")
        def policy(q, turns):
            if not turns:
                return ("bad call", "missing_tool", "x")
            if turns[-1].is_error:
                return ("use echo", "echo", "ok")
            return ("done", "FINISH", turns[-1].observation)
        traj = m.ReActAgent({"echo": lambda x: x.upper()}, policy).run("test")
        self.assertTrue(traj.success)
        self.assertEqual(traj.final_answer, "OK")
        self.assertTrue(traj.turns[0].is_error)

    def test_verifier_agent(self):
        m = load_mod("impl_verifier_agent", "implementations/verifier-agent/verifier_agent.py")
        self.assertAlmostEqual(m.pass_at_k(10, 2, 1), 0.2)
        cands = [
            m.Candidate("A", 0.9, (0.9, 0.1), (1, 0)),
            m.Candidate("B", 0.7, (0.8, 0.8), (1, 1)),
        ]
        self.assertEqual(m.best_of_n_prm(cands, "min").answer, "B")
        self.assertEqual(m.weaver_weighted_select(cands, [0.3, 0.9]).answer, "B")

    def test_self_improving_agent(self):
        m = load_mod("impl_self_improver", "implementations/self-improving-agent/self_improver.py")
        adv = m.grpo_group_advantages([1.0, 0.0, 1.0, 0.0])
        self.assertEqual(adv, [1.0, -1.0, 1.0, -1.0])
        kept = m.dapo_dynamic_filter([
            [m.Rollout("a", "x", 0.0), m.Rollout("a", "y", 0.0)],
            [m.Rollout("b", "x", 1.0), m.Rollout("b", "y", 0.0)],
        ])
        self.assertEqual(len(kept), 1)
        self.assertAlmostEqual(m.dapo_clipped_surrogate(1.25, 1.0, 0.20, 0.28), 1.25)

    def test_memory_agent(self):
        m = load_mod("impl_memory_agent", "implementations/memory-agent/memory_agent.py")
        mem = m.TieredMemoryAgent(fifo_limit=2)
        mem.observe("t1"); mem.observe("t2")
        self.assertTrue(mem.observe("t3"))
        self.assertEqual(mem.recall, ["t1"])
        mem.store("kyc", "verify passport hologram and MRZ checksum", "procedural")
        self.assertEqual(mem.retrieve("passport checksum")[0].key, "kyc")

    def test_multi_agent_system(self):
        m = load_mod("impl_multi_agent", "implementations/multi-agent-system/orchestrator.py")
        planner = lambda g: [m.SubTask("s1", "coder", "write"), m.SubTask("s2", "tester", "test")]
        workers = {
            "coder": lambda st, fb: "v2_code" if fb else "v1_code",
            "tester": lambda st, fb: "pass" if fb else "fail",
        }
        critic = lambda out: (out["s2"] == "pass", "fix tests")
        rep = m.MultiAgentOrchestrator(planner, workers, critic).execute("ship feature")
        self.assertTrue(rep.critic_approved)
        self.assertEqual(rep.rounds, 2)

    def test_evaluation_framework(self):
        m = load_mod("impl_evaluator", "implementations/evaluation-framework/evaluator.py")
        tasks = [m.EvalTask("1", "a", "A", 1.0), m.EvalTask("2", "b", "B", 2.0)]
        res = m.BenchmarkEvaluator().evaluate(tasks, lambda p: (p.upper(), 0.05, 100.0), trials_per_task=2)
        self.assertEqual(res["pass_at_1"], 1.0)
        self.assertEqual(res["pass_pow_k"], 1.0)
        self.assertEqual(res["cpst_usd"], 0.05)


if __name__ == "__main__":
    unittest.main()
