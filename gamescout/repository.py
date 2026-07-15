"""Repositorio para acceder a los datos."""

from typing import List

from sqlmodel import Session, select

from gamescout.database import get_engine
from gamescout.models import Product, ProductType
from gamescout.schemas import ScrapedProduct


class ProductRepository:
    """Repositorio para gestionar productos y categorías."""

    def __init__(self) -> None:
        """Inicializa el repositorio."""
        self.engine = get_engine()

    def get_or_create_type(self, name: str) -> ProductType:
        """Obtiene un tipo de producto o lo crea si no existe.
        Args:
            name: Nombre de la categoría.
        Returns:
            ProductType: Categoría existente o recién creada.
        """
        with Session(self.engine) as session:
            product_type = session.exec(
                select(ProductType).where(
                    ProductType.name == name
                )
            ).first()
        
            if product_type is not None:
                return product_type
        
            product_type = ProductType(name=name)
            session.add(product_type)
            session.commit()
            session.refresh(product_type)

            return product_type
    
    
    def upsert_products(
        self, 
        products: List[ScrapedProduct],
    ) -> None:
        """Inserta productos evitando duplicados.
        Args:
            products: Lista de productos a almacenar.
        Returns:
            None
        """
        with Session(self.engine) as session:
            for scraped_product in products:
                 
                existing = session.exec(
                    select(Product).where(
                        Product.product_id == scraped_product.product_id
                    )
                ).first()
                
                if existing is not None:
                    continue

                product_type = session.exec(
                    select(ProductType).where(
                        ProductType.name == scraped_product.type_name
                    )
                ).first()

                if product_type is None:
                    product_type = ProductType(name=scraped_product.type_name)
                    session.add(product_type)
                    session.flush()
                    session.refresh(product_type)
                
                product = Product(
                    product_id=scraped_product.product_id,
                    title=scraped_product.title,
                    price_eur=scraped_product.price_eur,
                    type_id=product_type.id,
                )
                session.add(product)

            session.commit()

    def get_top_n(self, n: int) -> List[Product]:
        """Obtiene los N productos más caros.
        Args:
            n: Cantidad de productos a retornar.
        Returns:
            List[Product]: Lista de productos ordenados por precio descendente.
        """
        with Session(self.engine) as session:
            products = session.exec(
                select(Product)
                .order_by(Product.price_eur.desc())
                .limit(n)
            ).all()

            # Fuerza la carga de la relación para poder acceder a product.type.name
            for product in products:
                _ = product.type

            return list(products)
        
    def get_products_by_type(self, type_name: str) -> List[Product]:
        """Obtiene todos los productos de una categoría.
        Args:
            type_name: Nombre de la categoría.
        Returns:
            List[Product]: Lista de productos pertenecientes a la categoría.
        """
        with Session(self.engine) as session:
            product_type = session.exec(
                select(ProductType).where(
                    ProductType.name == type_name
                )
            ).first()

            if product_type is None:
                return []

            _ = product_type.products

            return list(product_type.products)


            
