#  RiskFlow - Microsserviço Antifraude com IA

O **RiskFlow** é um sistema de detecção de fraudes financeiras em tempo real, construído com uma arquitetura de **Microsserviços Assíncronos**. Ele é projetado para receber transações, enfileirá-las e processá-las em background utilizando um modelo de Inteligência Artificial (Machine Learning), garantindo alta disponibilidade e tempo de resposta (latency) na casa dos milissegundos para a aplicação cliente.

##  Arquitetura do Sistema

O projeto resolve o problema clássico de gargalo de processamento em requisições pesadas separando a recepção dos dados da análise real.

1. **API (FastAPI):** Recebe o payload da transação financeira e retorna uma confirmação imediata ao usuário.
2. **Mensageria (Redis):** Atua como um *Message Broker*, enfileirando as transações recebidas de forma segura.
3. **Processamento (Worker/Python):** Consome a fila do Redis continuamente em background.
4. **Inteligência Artificial (Scikit-Learn):** Aplica o modelo não-supervisionado **Isolation Forest** para classificar a transação como anomalia (fraude) ou normal.
5. **Auditoria (PostgreSQL):** Persiste o histórico e o resultado da análise no banco de dados relacional usando SQLAlchemy (ORM).

##  Tecnologias Utilizadas

* **Backend:** Python 3.9, FastAPI, Uvicorn, Pydantic
* **Machine Learning:** Scikit-Learn (Isolation Forest), NumPy, Joblib
* **Banco de Dados & ORM:** PostgreSQL, SQLAlchemy, Psycopg2
* **Fila / Mensageria:** Redis
* **DevOps / Infraestrutura:** Docker, Docker Compose

##  Como Executar Localmente

Como o projeto é totalmente containerizado, você só precisa do **Docker** e do **Docker Compose** instalados na sua máquina.

1. Clone o repositório:
```bash
git clone [https://github.com/Kayoouken/riskflow-mvp.git](https://github.com/Kayoouken/riskflow-mvp.git)
cd riskflow-mvp