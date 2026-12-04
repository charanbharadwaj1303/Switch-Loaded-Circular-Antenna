"""Tests of the reconstructed example using synthetic inputs."""
import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("example", Path(__file__).resolve().parents[1] / "examples/reconstructed/example.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class ExampleTests(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.switch_states(2), [(0,0),(0,1),(1,0),(1,1)])
        self.assertEqual(len(set(m.switch_states(3))), 8)
        with self.assertRaises(ValueError): m.switch_states(0)
if __name__ == "__main__":
    unittest.main()
