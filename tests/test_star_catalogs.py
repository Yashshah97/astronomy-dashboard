import unittest
from astronomy_dashboard import star_catalogs

class TestStarCatalogs(unittest.TestCase):

    def test_load_star_catalog(self):
        data = {
            1: {"name": "Alpha Centauri", "ra": 14.5, "dec": -60},
            2: {"name": "Betelgeuse", "ra": 17.3, "dec": 7}
        }
        catalog = star_catalogs.load_star_catalog(data)
        self.assertEqual(len(catalog.stars), 2)

    def test_query_stars(self):
        data = {
            1: {"name": "Alpha Centauri", "ra": 14.5, "dec": -60},
            2: {"name": "Betelgeuse", "ra": 17.3, "dec": 7}
        }
        catalog = star_catalogs.load_star_catalog(data)
        results = star_catalogs.query_stars(catalog, 10, 20, -90, 0)
        self.assertEqual(len(results), 1)

    def test_get_star_by_id(self):
        data = {
            1: {"name": "Alpha Centauri", "ra": 14.5, "dec": -60},
            2: {"name": "Betelgeuse", "ra": 17.3, "dec": 7}
        }
        catalog = star_catalogs.load_star_catalog(data)
        self.assertIsNotNone(catalog.get_star_by_id(1))

    def test_get_stars_by_name(self):
        data = {
            1: {"name": "Alpha Centauri", "ra": 14.5, "dec": -60},
            2: {"name": "Betelgeuse", "ra": 17.3, "dec": 7}
        }
        catalog = star_catalogs.load_star_catalog(data)
        results = catalog.get_stars_by_name("Alpha Centauri")
        self.assertEqual(len(results), 1)

if __name__ == "__main__":
    unittest.main()
