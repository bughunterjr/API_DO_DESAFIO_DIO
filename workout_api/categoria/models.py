import uuid

from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from workout_api.contrib.database import Base


class CategoriaModel(Base):
    __tablename__ = "categorias"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(50), unique=True, nullable=False)

    atletas = relationship(
        "AtletaModel",
        back_populates="categoria",
        cascade="all, delete-orphan"
    )
