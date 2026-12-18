"""Smoke tests for tests_test_astra_tui."""
import unittest

from astronomy_dashboard import tests_test_astra_tui


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(tests_test_astra_tui, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(tests_test_astra_tui) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
