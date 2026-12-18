import unittest
from astronomy_dashboard import dashboard

class TestDashboard(unittest.TestCase):
    def test_Panel_init(self):
        panel = dashboard.Panel("Test Panel")
        self.assertEqual(panel.name, "Test Panel")
        self.assertEqual(panel.content, "")

    def test_Dashboard_add_panel(self):
        stdscr = object()  # Mock a curses window
        dash = dashboard.Dashboard(stdscr)
        panel = dashboard.Panel("Test Panel")
        dash.add_panel(panel)
        self.assertIn(panel.name, dash.panels)

    def test_Dashboard_remove_panel(self):
        stdscr = object()  # Mock a curses window
        dash = dashboard.Dashboard(stdscr)
        panel = dashboard.Panel("Test Panel")
        dash.add_panel(panel)
        dash.remove_panel(panel.name)
        self.assertNotIn(panel.name, dash.panels)

    def test_Dashboard_update_panel(self):
        stdscr = object()  # Mock a curses window
        dash = dashboard.Dashboard(stdscr)
        panel = dashboard.Panel("Test Panel")
        dash.add_panel(panel)
        dash.update_panel(panel.name, "New content")
        self.assertEqual(dash.panels[panel.name].content, "New content")

    def test_Dashboard_render(self):
        stdscr = object()  # Mock a curses window
        dash = dashboard.Dashboard(stdscr)
        panel1 = dashboard.Panel("Panel 1")
        panel2 = dashboard.Panel("Panel 2")
        dash.add_panel(panel1)
        dash.add_panel(panel2)
        dash.render()
        # No assertions here, as this method doesn't return anything

if __name__ == "__main__":
    unittest.main()
