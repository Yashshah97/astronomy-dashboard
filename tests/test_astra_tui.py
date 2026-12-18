import unittest
from unittest.mock import patch, MagicMock
from astronomy_dashboard import astra_tui

class TestAstraTui(unittest.TestCase):

    @patch('argparse.ArgumentParser')
    def test_astra_tui_init(self, mock_argparse):
        app = astra_tui.AstraTui()
        self.assertIsInstance(app.parser, mock_argparse.return_value)

    @patch('curses.initscr')
    @patch('datetime.datetime.now')
    def test_astra_tui_run(self, mock_datetime, mock_curses):
        with patch.object(astra_tui, 'update_ui') as mock_update_ui:
            app = astra_tui.AstraTui()
            app.run()
            self.assertTrue(mock_curses.called)
            self.assertTrue(mock_datetime.called)
            mock_update_ui.assert_called_once()

    def test_astra_tui_update_ui(self):
        app = astra_tui.AstraTui()
        with patch.object(app, 'now') as mock_now:
            mock_now.return_value = '2022-01-01 12:00:00'
            stdscr = MagicMock()
            app.update_ui(stdscr)
            self.assertEqual(stdscr.addstr.call_args_list[0][0], (0, 0))
            self.assertEqual(stdscr.addstr.call_args_list[0][1], f'Current Time: {mock_now.return_value}')

if __name__ == '__main__':
    unittest.main()
