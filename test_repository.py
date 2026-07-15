from gamescout.database import create_db_and_tables
from gamescout.repository import ProductRepository

create_db_and_tables()

repo = ProductRepository()

t1 = repo.get_or_create_type("Action")
t2 = repo.get_or_create_type("Action")

print(t1.id)
print(t2.id)
print(t1.id == t2.id)