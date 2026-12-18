"""
Astronomy TUI Dashboard - Curses dashboard logic and panel management.

This module contains the core logic for managing panels in the curses-based
dashboard. It provides methods to add, remove, and update panels.
"""

import curses
from typing import List, Dict

class Panel:
    """Represents a single panel in the dashboard."""
    def __init__(self, name: str):
        self.name = name
        self.content = ""

class Dashboard:
    """Manages multiple panels in the curses-based dashboard."""
    def __init__(self, stdscr: curses.window):
        self.stdscr = stdscr
        self.panels: Dict[str, Panel] = {}

    def add_panel(self, panel: Panel) -> None:
        """
        Adds a new panel to the dashboard.

        :param panel: The panel to be added.
        """
        self.panels[panel.name] = panel

    def remove_panel(self, name: str) -> None:
        """
        Removes a panel from the dashboard by its name.

        :param name: The name of the panel to be removed.
        """
        if name in self.panels:
            del self.panels[name]

    def update_panel(self, name: str, content: str) -> None:
        """
        Updates the content of an existing panel.

        :param name: The name of the panel to be updated.
        :param content: The new content for the panel.
        """
        if name in self.panels:
            self.panels[name].content = content

    def render(self) -> None:
        """Renders all panels in the dashboard."""
        y, x = 0, 0
        for panel_name, panel in sorted(self.panels.items()):
            self.stdscr.addstr(y, x, f"Panel: {panel.name}")
            self.stdscr.addstr(y + 1, x, panel.content)
            y += 2

def main(stdscr: curses.window) -> None:
    """Entry point for the dashboard."""
    dash = Dashboard(stdscr)

    # Example usage
    dash.add_panel(Panel("Stars"))
    dash.add_panel(Panel("Planets"))

    while True:
        dash.render()
        stdscr.refresh()

if __name__ == "__main__":
    curses.wrapper(main)
