"""Configuración de la base de datos."""

from sqlmodel import SQLModel, create_engine

from gamescout import models
from gamescout.config import DATABASE_URL

engine = create_engine(DATABASE_URL)


def get_engine():
    """Retorna el motor de la base de datos.

    Returns:
        Engine: Motor de SQLAlchemy.
    """
    return engine


def create_db_and_tables() -> None:
    """Crea todas las tablas definidas mediante SQLModel."""
    SQLModel.metadata.create_all(engine)
