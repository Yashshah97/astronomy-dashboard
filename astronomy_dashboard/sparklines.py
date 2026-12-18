"""
Sparkline rendering and updating logic.

This module contains the functionality for rendering sparklines in the TUI dashboard.
"""

import math
from typing import List, Tuple

class Sparkline:
    """A simple sparkline representation."""
    
    def __init__(self, data: List[float]):
        self.data = data
    
    def render(self) -> str:
        """
        Render the sparkline as a string.

        The rendered string is in the format of a CSV with two columns.
        The first column represents the x-values and the second column represents
        the y-values. This allows for easy plotting of the sparkline using any
        library that supports CSV data.

        :return: A string representing the sparkline as CSV.
        """
        return ",".join(map(str, self.data))

    def update(self, new_data: List[float]) -> None:
        """
        Update the sparkline with new data.

        The new data is merged with the existing data and sorted in ascending order.
        
        :param new_data: A list of float values representing the new data points.
        """
        self.data.extend(new_data)
        self.data.sort()

def render_sparklines(sparklines: List[Sparkline]) -> str:
    """
    Render multiple sparklines as a single string.

    Each sparkline is rendered on its own line and separated by an empty line.

    :param sparklines: A list of Sparkline objects to render.
    :return: A string representing the rendered sparklines.
    """
    return "\n\n".join(sparkline.render() for sparkline in sparklines)
