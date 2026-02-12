from sqlachemy import create_engine
from sqlachemy.ext.declarative import declarative_base
from sqalachemy.orm import sessionmaker
import os

## Pegando a url de conexao das variaveis de ambiente
# Se não tiver usa essa padrao msm
DATABASE_URL = os.getnv("DATABASE_URL", "postgresql://adminsegredo@db/riskflow_db")

##Criando a engine que gerencia a conexao
engine = create_engine(DATABASE_URL)

##Sessao local pra fazer as querys
SessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)

Base = declarative_base()

##Funcao pra pegar o bando em cada request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()