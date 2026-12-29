# API HATVP

Application auto-hébergeable qui facilite l'accès au [répertoire des représentants d'intérêts de la HATVP](https://www.hatvp.fr/open-data-repertoire/).

La Haute Autorité pour la Transparence de la Vie Publique publie les données du répertoire des représentants d'intérêts (organisations inscrites, dirigeants, collaborateurs, clients, exercices d'activité de lobbying, etc.) sous forme d'archives JSON et CSV. Cette application les télécharge, les structure dans une base PostgreSQL et les expose via une API REST prête à interroger : plus besoin de télécharger et de traiter les fichiers bruts à la main.

## Fonctionnalités

- **Ingestion automatisée** : téléchargement des données du répertoire et remplissage de la base.
- **Base PostgreSQL structurée** : modèle relationnel (représentants, affiliations, bénéficiaires, dirigeants, exercices, etc.).
- **API REST** : consultation des données, avec documentation interactive générée automatiquement.
- **Auto-hébergeable** : un seul `docker compose up` suffit.

## Données sources

- Page open data du répertoire : <https://www.hatvp.fr/open-data-repertoire/>
  - Données du répertoire (JSON, ~80 Mo)
  - Archives « vues fusionnées » (CSV, ~10 Mo)
  - Notice explicative des archives CSV (PDF)

Les données sont réutilisables sous [Licence Ouverte / Etalab 2.0](https://www.etalab.gouv.fr/wp-content/uploads/2014/05/Licence_Ouverte.pdf). Ce projet ne fait que les redistribuer sous forme d'API : créditez la HATVP si vous les réutilisez.

## Architecture

```mermaid
flowchart LR
  hatvp["HATVP\n(répertoire des représentants\nd'intérêts : JSON / CSV)"] -->|téléchargement| ingest["Service ingest\nCLI Python"]
  ingest --> pg[("PostgreSQL")]
  api["Service API\nFastAPI + SQLModel"] --> pg
  user["Utilisateur"] -->|requêtes REST| api
```

Deux services partagent la même image Docker et la même base :

- **`api`** : application FastAPI qui expose les données en lecture seule sur le port **8000**.
- **`ingest`** : tâche à la demande (CLI) qui télécharge les fichiers HATVP et remplit la base. Le service `api` reste disponible pendant une ingestion.
- **`db`** : PostgreSQL, exposé sur le port **5432**.

## Démarrage rapide

Prérequis : [Docker](https://docs.docker.com/get-docker/) et Docker Compose.

```bash
# 1. Cloner le dépôt
git clone https://github.com/<votre-compte>/hatvp-api.git
cd hatvp-api

# 2. Créer votre fichier de configuration
cp .env.example .env

# 3. Renseigner .env avec vos identifiants
```

Ouvrez `.env` et complétez les variables : c'est là que vivent les identifiants de la base, jamais dans le code. Un exemple de contenu :

```env
POSTGRES_USER=dev
POSTGRES_PASSWORD=un-mot-de-passe-solide
POSTGRES_DB=hatvpdb
DATABASE_URL=postgresql://dev:un-mot-de-passe-solide@db:5432/hatvpdb
```

Le `DATABASE_URL` doit reprendre l'utilisateur, le mot de passe et le nom de base définis juste au-dessus (le serveur reste `db`, nom du service Compose).

```bash
# 4. Démarrer la base et l'API
docker compose --env-file .env up -d

# 5. Créer le schéma et charger les données
docker compose run --rm ingest full
```

L'API est alors disponible sur <http://localhost:8000> et sa documentation interactive sur <http://localhost:8000/docs>.

Pour rejouer la mise à jour des données plus tard :

```bash
docker compose run --rm ingest full    # télécharger + remplir
docker compose run --rm ingest tables  # recréer uniquement le schéma
```

### Configuration

| Variable         | Rôle                                  | Exemple                                        |
| ---------------- | ------------------------------------- | ---------------------------------------------- |
| `POSTGRES_USER`  | Utilisateur PostgreSQL                | `dev`                                          |
| `POSTGRES_PASSWORD` | Mot de passe PostgreSQL            | `un-mot-de-passe-solide`                       |
| `POSTGRES_DB`    | Nom de la base                        | `hatvpdb`                                      |
| `DATABASE_URL`   | Chaîne de connexion utilisée par l'app | `postgresql://dev:***@db:5432/hatvpdb`        |

`.env` est ignoré par Git : ne le versionnez jamais. `.env.example` sert de modèle et, lui, est versionné.

## Documentation

- [Guide d'usage de l'API](docs/api.md) : ressources disponibles, exemples de requêtes.
- Documentation interactive générée par FastAPI : <http://localhost:8000/docs> (OpenAPI : `/openapi.json`).

## Structure du projet

```
app/
├── api/        # application FastAPI (main + routers)
├── ingest/     # CLI d'ingestion (téléchargement + remplissage)
├── models/     # modèles SQLModel (schéma de la base)
└── database/   # moteur de connexion PostgreSQL
```

## Développement

Le code source est monté dans les conteneurs (bind mount) avec `uvicorn --reload` : toute modification locale est prise en compte sans reconstruire l'image.

```bash
uv sync                # installer les dépendances localement
docker compose build   # reconstruire l'image après un changement de dépendances
```

## Licence

À définir. 
Les données sources restent sous Licence Ouverte Etalab 2.0.

## Remerciements

Données du répertoire des représentants d'intérêts publiées par la [HATVP](https://www.hatvp.fr/) sous Licence Ouverte Etalab.