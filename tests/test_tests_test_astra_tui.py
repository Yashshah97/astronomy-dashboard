import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from contextlib import redirect_stdout
from astronomy_dashboard import tests_test_astra_tui

class TestTestAstraTui(unittest.TestCase):

    def test_imports(self):
        """Test imports."""
        from astronomy_dashboard.astra_tui import AstraTui
        self.assertIsNotNone(AstraTui)

    @patch('astronomy_dashboard.tests_test_astra_tui.AstraTui')
    def test_init(self, mock_astra_tui):
        """Test init method of TestAstraTui class."""
        from astronomy_dashboard.tests_test_astra_tui import TestAstraTui
        instance = TestAstraTui()
        self.assertIsInstance(instance, unittest.TestCase)

    @patch('astronomy_dashboard.tests_test_astra_tui.AstraTui')
    def test_add_panel(self, mock_astra_tui):
        """Test add_panel method of AstraTui class."""
        from astronomy_dashboard.astra_tui import AstraTui
        astra = AstraTui()
        with patch.object(astra, 'add_panel') as mock_add_panel:
            instance = tests_test_astra_tui.TestAstraTui()
            instance.test_add_panel()
            mock_add_panel.assert_called_once_with('Star Catalog')

    @patch('astronomy_dashboard.tests_test_astra_tui.AstraTui')
    def test_render(self, mock_astra_tui):
        """Test render method of AstraTui class."""
        from astronomy_dashboard.astra_tui import AstraTui
        astra = AstraTui()
        with patch.object(astra, 'add_panel') as mock_add_panel:
            instance = tests_test_astra_tui.TestAstraTui()
            instance.test_render()
            mock_add_panel.assert_called_once_with('Star Catalog')
            output = StringIO()
            with redirect_stdout(output):
                astra.render()
            self.assertIn('Star Catalog', output.getvalue())

if __name__ == '__main__':
    unittest.main()
