from fastapi import APIRouter

from workout_api.atleta.routers import router as atleta
from workout_api.categoria.routers import router as categorias
from workout_api.centro_treinamento.routers import router as centro_treinamento

api_router = APIRouter()

api_router.include_router(atleta, prefix="/atletas", tags=["atletas"])
api_router.include_router(categorias, prefix="/categorias", tags=["categorias"])
api_router.include_router(
    centro_treinamento,
    prefix="/centros_treinamento",
    tags=["centros_treinamento"],
)

