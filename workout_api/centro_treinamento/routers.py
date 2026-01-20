from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from workout_api.centro_treinamento.models import CentroTreinamentoModel
from workout_api.centro_treinamento.schemas import (
    CentroTreinamentoIn,
    CentroTreinamentoOut
)
from workout_api.contrib.database import get_db


router = APIRouter()


@router.get(
    "/",
    response_model=list[CentroTreinamentoOut]
)
def listar_centros(db: Session = Depends(get_db)):
    return db.query(CentroTreinamentoModel).all()


@router.post(
    "/",
    response_model=CentroTreinamentoOut,
    status_code=status.HTTP_201_CREATED
)
def criar_centro(
    centro_in: CentroTreinamentoIn,
    db: Session = Depends(get_db)
):
    centro = CentroTreinamentoModel(**centro_in.model_dump())
    db.add(centro)
    db.commit()
    db.refresh(centro)
    return centro


@router.put(
    "/{centro_id}",
    response_model=CentroTreinamentoOut
)
def atualizar_centro(
    centro_id: UUID,
    centro_in: CentroTreinamentoIn,
    db: Session = Depends(get_db)
):
    centro = db.get(CentroTreinamentoModel, centro_id)

    if not centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Centro de treinamento não encontrado"
        )

    for campo, valor in centro_in.model_dump().items():
        setattr(centro, campo, valor)

    db.commit()
    db.refresh(centro)
    return centro


@router.delete(
    "/{centro_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def deletar_centro(
    centro_id: UUID,
    db: Session = Depends(get_db)
):
    centro = db.get(CentroTreinamentoModel, centro_id)

    if not centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Centro de treinamento não encontrado"
        )

    db.delete(centro)
    db.commit()
