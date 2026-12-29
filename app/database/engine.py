import os

from sqlmodel import create_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://dev:dev@localhost:5432/hatvpdb",
)

engine = create_engine(DATABASE_URL)
