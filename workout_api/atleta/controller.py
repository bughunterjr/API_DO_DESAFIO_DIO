from datetime import datetime
from uuid import uuid4

from fastapi import APIRouter, Body, HTTPException, status
from pydantic import UUID4
from sqlalchemy.future import select
from sqlalchemy.orm import joinedload

from workout_api.atleta.schemas import AtletaIn, AtletaOut, AtletaUpdate
from workout_api.atleta.models import AtletaModel
from workout_api.categorias.models import CategoriaModel
from workout_api.centro_treinamento.models import CentroTreinamentoModel
from workout_api.contrib.dependencies import DatabaseDependency

router = APIRouter()


@router.post(
    '/',
    summary='Criar um novo atleta',
    status_code=status.HTTP_201_CREATED,
    response_model=AtletaOut
)
async def post(db_session: DatabaseDependency, atleta_in: AtletaIn = Body(...)):

    categoria = (
        await db_session.execute(
            select(CategoriaModel).filter_by(nome=atleta_in.categoria.nome)
        )
    ).scalars().first()

    if not categoria:
        raise HTTPException(
            status_code=400,
            detail='Categoria não encontrada'
        )

    centro = (
        await db_session.execute(
            select(CentroTreinamentoModel).filter_by(nome=atleta_in.centro_treinamento.nome)
        )
    ).scalars().first()

    if not centro:
        raise HTTPException(
            status_code=400,
            detail='Centro de treinamento não encontrado'
        )

    atleta = AtletaModel(
        id=uuid4(),
        created_at=datetime.utcnow(),
        nome=atleta_in.nome,
        cpf=atleta_in.cpf,
        idade=atleta_in.idade,
        peso=atleta_in.peso,
        altura=atleta_in.altura,
        sexo=atleta_in.sexo,
        categoria_id=categoria.pk_id,
        centro_treinamento_id=centro.pk_id,
    )

    db_session.add(atleta)
    await db_session.commit()
    await db_session.refresh(atleta)

    return atleta


@router.get(
    '/',
    summary='Consultar todos os atletas',
    response_model=list[AtletaOut]
)
async def query(db_session: DatabaseDependency):

    atletas = (
        await db_session.execute(
            select(AtletaModel)
            .options(
                joinedload(AtletaModel.categoria),
                joinedload(AtletaModel.centro_treinamento),
            )
        )
    ).scalars().all()

    return atletas
