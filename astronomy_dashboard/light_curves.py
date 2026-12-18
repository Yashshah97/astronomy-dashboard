"""
Light curve data models and plotting module.

This module provides data structures to represent light curves and functions to plot them.
"""

from typing import List, Dict
import math

class LightCurve:
    """
    A light curve is a sequence of observations with timestamps and magnitudes.
    
    Attributes:
        timestamps (List[float]): A list of observation timestamps in JD.
        magnitudes (List[float]): A list of observation magnitudes.
    """

    def __init__(self, timestamps: List[float], magnitudes: List[float]):
        """
        Initialize a light curve.

        Args:
            timestamps (List[float]): A list of observation timestamps in JD.
            magnitudes (List[float]): A list of observation magnitudes.
        """
        self.timestamps = timestamps
        self.magnitudes = magnitudes

    def plot(self) -> str:
        """
        Plot the light curve as a string.

        Returns:
            str: A string representation of the light curve plot.
        """
        # Simple plotting using ASCII art
        plot_str = ""
        for i in range(len(self.timestamps)):
            plot_str += f"{self.timestamps[i]:.2f} {self.magnitudes[i]:.4f}\n"
        return plot_str

class Sparkline:
    """
    A sparkline is a small, simple graph used to show trends.
    
    Attributes:
        data (List[float]): The data points for the sparkline.
    """

    def __init__(self, data: List[float]):
        """
        Initialize a sparkline.

        Args:
            data (List[float]): The data points for the sparkline.
        """
        self.data = data

    def plot(self) -> str:
        """
        Plot the sparkline as a string.

        Returns:
            str: A string representation of the sparkline plot.
        """
        # Simple plotting using ASCII art
        min_val = min(self.data)
        max_val = max(self.data)
        range_val = max_val - min_val
        plot_str = ""
        for i in range(len(self.data)):
            height = int((self.data[i] - min_val) / range_val * 20)
            plot_str += "*" * (height + 1) + "\n"
        return plot_str

def calculate_mean_magnitude(light_curve: LightCurve) -> float:
    """
    Calculate the mean magnitude of a light curve.

    Args:
        light_curve (LightCurve): The light curve to calculate the mean magnitude for.

    Returns:
        float: The mean magnitude.
    """
    if not light_curve.timestamps or not light_curve.magnitudes:
        return 0.0
    return sum(light_curve.magnitudes) / len(light_curve.magnitudes)

def calculate_median_magnitude(light_curve: LightCurve) -> float:
    """
    Calculate the median magnitude of a light curve.

    Args:
        light_curve (LightCurve): The light curve to calculate the median magnitude for.

    Returns:
        float: The median magnitude.
    """
    if not light_curve.timestamps or not light_curve.magnitudes:
        return 0.0
    sorted_magnitudes = sorted(light_curve.magnitudes)
    n = len(sorted_magnitudes)
    if n % 2 == 1:
        return sorted_magnitudes[n // 2]
    else:
        return (sorted_magnitudes[n // 2 - 1] + sorted_magnitudes[n // 2]) / 2
