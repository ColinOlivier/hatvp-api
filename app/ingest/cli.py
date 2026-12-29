import argparse

from sqlmodel import SQLModel

from ..database import engine
from ..models import *
from .logging import log
from .populate import run_population


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingestion des données HATVP")
    parser.add_argument(
        "command",
        choices=["tables", "full"],
        help="tables: créer le schéma | full: télécharger + remplir",
    )
    args = parser.parse_args()

    SQLModel.metadata.create_all(engine)
    if args.command == "full":
        run_population()
        log.info("Ingestion terminée")


if __name__ == "__main__":
    main()
