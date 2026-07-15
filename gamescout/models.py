"""Modelos de datos del proyecto."""

from datetime import datetime

from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel

class ProductType(SQLModel, table=True):
    """Representa un tipo o categoría de un producto.
    
    Atributos:
        id: Identificador único de la categoría.
        name: Nombre de la categoría.
        products: Lista de productos asociados.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True, min_length=1)

    products: List["Product"] = Relationship(back_populates="type")

class Product(SQLModel, table=True):
    """Representa un producto extraído del catálogo.
    Atributos:
        id: Identificador interno.
        product_id: Identificador del producto en la URL.
        title: Nombre del producto.
        price_eur: Precio del producto en euros.
        scraped_at: Fecha y hora de extracción.
        type_id: Llave foránea hacia ProductType.
        type: Tipo del producto.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    product_id: int = Field(index=True, unique=True, ge=1)
    title: str = Field(min_length=1)
    price_eur: float = Field(ge=0)

    scraped_at: datetime = Field(default_factory=datetime.utcnow)

    type_id: int = Field(foreign_key="producttype.id")

    type: Optional[ProductType] = Relationship(back_populates="products")
    