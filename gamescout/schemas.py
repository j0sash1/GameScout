""""""

from dataclasses import dataclass

@dataclass
class ScrapedProduct:
    """Representa un producto obtenido por el scraper."""
    product_id: int
    title: str
    price_eur: float
    type_name: str