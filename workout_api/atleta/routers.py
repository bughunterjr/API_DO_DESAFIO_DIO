from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def listar_atletas():
    return {"msg": "Atletas OK"}

