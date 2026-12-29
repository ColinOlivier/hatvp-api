from fastapi import FastAPI

from .action_menee import router as action_menee_router
from .affiliation import router as affiliation_router
from .beneficiaire import router as beneficiaire_router
from .client import router as client_router
from .collaborateur import router as collaborateur_router
from .decision_concernee import router as decision_concernee_router
from .dirigeant import router as dirigeant_router
from .domaine_intervention import router as domaine_intervention_router
from .exercice import router as exercice_router
from .ministere_aai_api import router as ministere_aai_api_router
from .niveau_intervention import router as niveau_intervention_router
from .objet_activite import router as objet_activite_router
from .observation import router as observation_router
from .representant import router as representant_router
from .secteur_activite import router as secteur_activite_router


def include_router(app: FastAPI):
    app.include_router(action_menee_router)
    app.include_router(affiliation_router)
    app.include_router(beneficiaire_router)
    app.include_router(client_router)
    app.include_router(collaborateur_router)
    app.include_router(decision_concernee_router)
    app.include_router(dirigeant_router)
    app.include_router(domaine_intervention_router)
    app.include_router(exercice_router)
    app.include_router(ministere_aai_api_router)
    app.include_router(niveau_intervention_router)
    app.include_router(objet_activite_router)
    app.include_router(observation_router)
    app.include_router(representant_router)
    app.include_router(secteur_activite_router)
