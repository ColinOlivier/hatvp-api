import zipfile
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlretrieve

import pandas as pd
from sqlmodel import Session

from app.database import engine

from ..models import (
    ActionMenee,
    Affiliation,
    Beneficiaire,
    Client,
    Collaborateur,
    DecisionConcernee,
    Dirigeant,
    DomaineIntervention,
    Exercice,
    MinistereAaiApi,
    NiveauIntervention,
    ObjetActivite,
    Observation,
    Representant,
    SecteurActivite,
)
from .logging import log

HATVP_CSV_ZIP_FILE_URL = "https://www.hatvp.fr/agora/opendata/csv/Vues_Separees_CSV.zip"
UNZIP_PATH = "/tmp"

TABLES_FILES_MAPPING = [
    (Representant, "1_informations_generales.csv"),
    (Dirigeant, "2_dirigeants.csv"),
    (Collaborateur, "3_collaborateurs.csv"),
    (Client, "4_clients.csv"),
    (Affiliation, "5_affiliations.csv"),
    (NiveauIntervention, "6_niveaux_intervention.csv"),
    (Exercice, "15_exercices.csv"),
    (ObjetActivite, "8_objets_activites.csv"),
    (DomaineIntervention, "7_domaines_intervention.csv"),
    (SecteurActivite, "9_secteurs_activites.csv"),
    (Observation, "14_observations.csv"),
    (ActionMenee, "10_actions_menees.csv"),
    (Beneficiaire, "11_beneficiaires.csv"),
    (DecisionConcernee, "12_decisions_concernees.csv"),
    (MinistereAaiApi, "13_ministeres_aai_api.csv"),
]

COLUMNS_FORMATS_MAPPING = [
    ("dateCessation", "%d/%m/%Y"),
    ("derniere_publication_activite", "%d/%m/%Y %H:%M:%S"),
    ("date_premiere_publication", "%d/%m/%Y %H:%M:%S"),
    ("dateAjout", "%d-%m-%Y %H:%M"),
    ("date_publication_activite", "%Y-%m-%d"),
    ("dateDesactivation", "%d-%m-%Y %H:%M"),
    ("date_debut", "%Y-%m-%d"),
    ("date_fin", "%Y-%m-%d"),
    ("publicationCourante_dateLd", "%d-%m-%Y"),
    ("date_publication", "%Y-%m-%d"),
]

def download_csv() -> str:
    log.info(f"Download CSV files from {HATVP_CSV_ZIP_FILE_URL}")
    try:
        local_filename, _ = urlretrieve(HATVP_CSV_ZIP_FILE_URL)
    except URLError as e:
        log.error(msg=str(e))
    return local_filename


def unzip_csv(local_filename: str) -> Path:
    log.info("Unzip CSV files")
    unzip_path = Path(UNZIP_PATH)
    if not unzip_path.exists():
        unzip_path.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(local_filename, "r") as zip_ref:
        zip_ref.extractall(path=unzip_path)

    return unzip_path / "Vues_Separees"

def ingest_csv_file(csv_file_path: Path, table, engine):
    log.info(f"Read {csv_file_path.name} with pandas")
    df = pd.read_csv(csv_file_path, sep=";")
    
    log.info("Reformat datetime columns")
    for c_name, format in COLUMNS_FORMATS_MAPPING:
        if c_name in df.columns.to_list():
            df[c_name] = pd.to_datetime(df[c_name], format=format)
    
    log.info("Insert data to database server")
    df.to_sql(
        str(table.__tablename__), con=engine, if_exists="append", index=False
    )
    log.info(f"Finish ingest {table.__tablename__}")

def run_population():
    local_filename = download_csv()
    unzip_path = unzip_csv(local_filename)

    with Session(engine) as session:
        for table, file_name in TABLES_FILES_MAPPING:
            log.info(f"Start ingest {table.__tablename__}")
            try:
                csv_file_path = unzip_path/file_name
                if not csv_file_path.exists():
                    raise FileNotFoundError(f"CSV file {csv_file_path} not found")

                ingest_csv_file(
                    csv_file_path,
                    table,
                    engine
                )
            except FileNotFoundError as e:
                log.error(str(e))
                return -1
            except pd.errors.DatabaseError as e:
                log.error(str(e))
                return -1
            except ValueError as e:
                log.error(str(e))
                return -1

        session.commit()
