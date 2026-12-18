import unittest
from astronomy_dashboard import light_curves

class TestLightCurves(unittest.TestCase):

    def test_calculate_mean_magnitude(self):
        timestamps = [1, 2, 3]
        magnitudes = [10, 20, 30]
        self.assertAlmostEqual(light_curves.calculate_mean_magnitude(light_curves.LightCurve(timestamps, magnitudes)), 20)

    def test_calculate_median_magnitude(self):
        timestamps = [1, 2, 3]
        magnitudes = [10, 20, 30]
        light_curve = light_curves.LightCurve(timestamps, magnitudes)
        self.assertAlmostEqual(light_curves.calculate_median_magnitude(light_curve), 20)

    def test_light_curve_plot(self):
        timestamps = [1, 2, 3]
        magnitudes = [10, 20, 30]
        plot_str = light_curves.LightCurve(timestamps, magnitudes).plot()
        self.assertIn("1.00 10.0000", plot_str)
        self.assertIn("2.00 20.0000", plot_str)
        self.assertIn("3.00 30.0000", plot_str)

    def test_sparkline_plot(self):
        data = [10, 20, 30]
        plot_str = light_curves.Sparkline(data).plot()
        self.assertIn("*" * 21, plot_str) # 21 is the maximum height for a value of 30

if __name__ == "__main__":
    unittest.main()
