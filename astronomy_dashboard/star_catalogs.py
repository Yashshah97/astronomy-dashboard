"""
Star catalog data models and queries.

This module defines classes for representing star catalogs and performing basic queries.
"""

from typing import List, Dict, Optional

class Star:
    """Represents a single star in the catalog."""

    def __init__(self, id: int, name: str, ra: float, dec: float):
        self.id = id
        self.name = name
        self.ra = ra  # Right Ascension in degrees
        self.dec = dec  # Declination in degrees

class StarCatalog:
    """Represents a collection of stars."""

    def __init__(self):
        self.stars = []

    def add_star(self, star: Star) -> None:
        """Add a new star to the catalog."""
        self.stars.append(star)

    def get_stars_by_name(self, name: str) -> List[Star]:
        """Get all stars with the given name."""
        return [star for star in self.stars if star.name == name]

    def get_star_by_id(self, id: int) -> Optional[Star]:
        """Get a single star by its ID."""
        for star in self.stars:
            if star.id == id:
                return star
        return None

def query_stars(catalog: StarCatalog, ra_min: float, ra_max: float, dec_min: float, dec_max: float) -> List[Star]:
    """Query the catalog for stars within a given region of the sky."""
    return [star for star in catalog.stars
            if ra_min <= star.ra <= ra_max and dec_min <= star.dec <= dec_max]

def load_star_catalog(data: Dict[int, Star]) -> StarCatalog:
    """Load a star catalog from a dictionary of data."""
    catalog = StarCatalog()
    for id, star_data in data.items():
        star = Star(id, **star_data)
        catalog.add_star(star)
    return catalog
