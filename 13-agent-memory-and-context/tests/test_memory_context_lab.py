import importlib.util
import sys
import unittest
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "examples" / "memory_context_lab.py"
_SPEC = importlib.util.spec_from_file_location("memory_context_lab", _PATH)
_MOD = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MOD
_SPEC.loader.exec_module(_MOD)


class TestMemoryContextLab(unittest.TestCase):
    def test_memgpt_eviction_and_archival_search(self):
        mgr = _MOD.MemGPTManager(max_fifo_items=2)
        mgr.push_message("m1")
        mgr.push_message("m2")
        evicted = mgr.push_message("m3")
        self.assertTrue(evicted)
        self.assertEqual(mgr.recall_store, ["m1"])
        mgr.archival_insert("Cartridges compresses KV cache via self-study.")
        self.assertEqual(len(mgr.archival_search("cartridges")), 1)

    def test_kv_compression_and_hkvd_selection(self):
        ratio = _MOD.kv_cache_bytes(100_000) / _MOD.kv_cache_bytes(2_000)
        self.assertAlmostEqual(ratio, 50.0)
        idx = _MOD.select_hkvd_tokens([0.05, 0.95, 0.10, 0.88, 0.02], ratio=0.40)
        self.assertEqual(idx, [1, 3])


if __name__ == "__main__":
    unittest.main()
