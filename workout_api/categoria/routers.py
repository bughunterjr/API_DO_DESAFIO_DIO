from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def listar_categorias():
    return {"msg": "Categorias OK"}
