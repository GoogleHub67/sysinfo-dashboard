import unittest

from sysinfo.collectors import collect_system_info


class CollectorTests(unittest.TestCase):
    def test_snapshot_has_expected_sections(self):
        data = collect_system_info()
        self.assertIn("system", data)
        self.assertIn("cpu", data)
        self.assertIn("memory", data)
        self.assertIn("disks", data)
        self.assertIn("network", data)

    def test_memory_values_are_non_negative(self):
        memory = collect_system_info()["memory"]
        self.assertGreaterEqual(memory["total"], 0)
        self.assertGreaterEqual(memory["available"], 0)


if __name__ == "__main__":
    unittest.main()
