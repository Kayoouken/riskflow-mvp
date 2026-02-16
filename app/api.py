from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .database import engine, Base, get_db
from .models import Transaction
import redis
import json


#cria as tabelas se não exisitarem
Base.metadata.create_all(bind=engine)

app = FastAPI()

#conexao redis
#hosts 'redis' container no dockercompose
redis_client = redis.Redis(host='redis', port=6379, db=0)

class transactionRequest(BaseModel):
    cliente_id: str
    valor: float
    score_risco: float

@app.post("/Analisare")

def analisar_transacao(request: transactionRequest):
    #converte pra dicionário
    dados = request.dict()

    #joga fila fraude, processando assicrono
    #converte pra json, para enviar dps
    redis_client.lpush("fila_fraude", json.dumps(dados))

    return {"msg": "transacao recebida, processando em background"}

@app.get("/transacoes") 
def listar_tudo(db: Session = Depends(get_db)):
    #busca ultimas 100 transacoes
    return db.query(Transaction).limit(100).all()   