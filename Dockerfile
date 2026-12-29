FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# On ne copie PAS le code source : il arrive par le bind mount au démarrage.
# Ça garantit que le conteneur exécute toujours ton code local à jour.

RUN useradd --create-home devuser
USER devuser

EXPOSE 8000

CMD ["uvicorn", "app.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]