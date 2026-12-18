"""
Unit tests for Astra TUI dashboard.

This module contains unit tests for the Astra TUI dashboard. These tests ensure that
the application behaves as expected and catches any potential bugs.
"""

import unittest
from io import StringIO
from contextlib import redirect_stdout

class TestAstraTui(unittest.TestCase):

    def test_init(self):
        """Test AstraTui initialization."""
        from astronomy_dashboard.astra_tui import AstraTui
        astra = AstraTui()
        self.assertEqual(astra.panels, [])

    def test_add_panel(self):
        """Test adding a panel to the dashboard."""
        from astronomy_dashboard.astra_tui import AstraTui
        astra = AstraTui()
        astra.add_panel('Star Catalog')
        self.assertIn('Star Catalog', astra.panels)

    def test_render(self):
        """Test rendering the dashboard."""
        from astronomy_dashboard.astra_tui import AstraTui
        astra = AstraTui()
        astra.add_panel('Star Catalog')
        output = StringIO()
        with redirect_stdout(output):
            astra.render()
        self.assertIn('Star Catalog', output.getvalue())

if __name__ == '__main__':
    unittest.main()
