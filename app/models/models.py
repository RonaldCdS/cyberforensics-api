import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base

class ForensicAnalyst(Base):
    __tablename__ = "forensic_analysts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    badge_number = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    role = Column(String, nullable=False)

    # Relacionamento: Um perito pode ter várias movimentações na cadeia de custódia
    custodies = relationship("ChainOfCustody", back_populates="analyst")


class Investigation(Base):
    __tablename__ = "investigations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    number = Column(String, unique=True, nullable=False)
    status = Column(String, nullable=False, default="Ativo") # Ativo, Suspenso, Arquivado
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relacionamento: Um inquérito pode ter várias evidências vinculadas
    evidences = relationship("Evidence", back_populates="investigation")


class Evidence(Base):
    __tablename__ = "evidences"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    investigation_id = Column(UUID(as_uuid=True), ForeignKey("investigations.id"), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String, nullable=False, default="APREENDIDA") # APREENDIDA, ARMAZENADA, EM_ANALISE, CONCLUIDA, DEVOLVIDA, DESTRUIDA
    original_hash = Column(String, nullable=False)
    final_hash = Column(String, nullable=True)

    # Relacionamentos
    investigation = relationship("Investigation", back_populates="evidences")
    custody_history = relationship("ChainOfCustody", back_populates="evidence")


class ChainOfCustody(Base):
    __tablename__ = "chain_of_custody"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    evidence_id = Column(UUID(as_uuid=True), ForeignKey("evidences.id"), nullable=False)
    analyst_id = Column(UUID(as_uuid=True), ForeignKey("forensic_analysts.id"), nullable=False)
    action = Column(String, nullable=False) # RECEBIMENTO, EXTRACAO_DE_DADOS, etc.
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relacionamentos
    evidence = relationship("Evidence", back_populates="custody_history")
    analyst = relationship("ForensicAnalyst", back_populates="custodies")