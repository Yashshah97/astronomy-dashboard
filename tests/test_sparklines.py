import unittest
from astronomy_dashboard import sparklines

class TestSparkline(unittest.TestCase):
    def test_render_sparkline(self):
        data = [1, 2, 3]
        sparkline = sparklines.Sparkline(data)
        self.assertEqual(sparkline.render(), "1,2,3")

    def test_update_sparkline(self):
        data = [1, 2, 3]
        new_data = [4, 5, 6]
        sparkline = sparklines.Sparkline(data)
        sparkline.update(new_data)
        self.assertEqual(sparkline.data, sorted([1, 2, 3, 4, 5, 6]))

    def test_render_sparklines(self):
        data1 = [1, 2, 3]
        data2 = [4, 5, 6]
        sparkline1 = sparklines.Sparkline(data1)
        sparkline2 = sparklines.Sparkline(data2)
        self.assertEqual(sparklines.render_sparklines([sparkline1, sparkline2]), "1,2,3\n\n4,5,6")

if __name__ == "__main__":
    unittest.main()
