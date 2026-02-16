from sqlalchemy import Column, Integer, Float, String, Boolean, DateTime
from sqlalchemy import func
from .database import Base

# Tabela que gucha o historico das trnasações

class Transaction(Base):
    __tablename__ = "transacoes"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(String) # id do usuario
    valor = Column(Float) #valor da compra
    score_risco = Column(Float) #score calculado pelo modelo externo
    is_fraude = Column(Boolean, default=False) #resultado da nossa IA
    data_criacao = Column(DateTime(timezone=True), server_default=func.now())