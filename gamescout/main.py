"""Punto de entrada del proyecto."""

from gamescout.database import create_db_and_tables


def main() -> None:
    """Ejecuta la aplicación."""
    create_db_and_tables()
    print("Base de datos creada correctamente.")


if __name__ == "__main__":
    main()