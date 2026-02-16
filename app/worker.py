import redis 
import json
import time
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import Transaction
from .ml_engine import FraudDetector

#inicializa conexoes
r = redis.Redis(host='redis',port=6379, db=0)
detector = FraudDetector() # carrega a IA na memoria

def processar():
    print("Worker iniciando... esperando jobs na fila redis.")
    db = SessionLocal()

    while True:
        # brpop = blocking right pop (espera chegar algo na fila)
        # timeout=0 significa esperar pra sempre
        fila, dados_json = r.brpop("fila_fraude", timeout=0)

        if dados_json:
            dados = json.loads(dados_json)
            print(f"Processando transacao do cliente {dados['cliente_ide']}")

            #passando pro modelo de ML
            is_fraud = detector.predict(dados['valor'])

            #salvando resultado
            nova_transacao = Transaction(
                cliente_id=dados['cliente_id'],
                valor=dados['valor'],
                score_risco=dados['score_risco'],
                is_fraude=is_fraud
            )


            db.add(nova_transacao)
            db.commit()

            #log simples pra debuggart
            status = 'FRAUDE' if is_fraud else 'OK'
            print(f"Resultado: {status} | Valor: {dados['valor']}")


if __name__ == "__main__":
    try:
        processar()
    except Exception as e:
        print(f"Erro fatal no worker: {e}")