import uuid

from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from workout_api.contrib.database import Base


class AtletaModel(Base):
    __tablename__ = "atletas"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(50), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    idade = Column(Integer)
    peso = Column(Float)
    altura = Column(Float)
    sexo = Column(String(1))

    categoria_id = Column(
        UUID(as_uuid=True),
        ForeignKey("categorias.id"),
        nullable=False
    )

    centro_treinamento_id = Column(
        UUID(as_uuid=True),
        ForeignKey("centros_treinamento.id"),
        nullable=False
    )

    categoria = relationship("CategoriaModel", back_populates="atletas")
    centro_treinamento = relationship(
        "CentroTreinamentoModel",
        back_populates="atletas"
    )
