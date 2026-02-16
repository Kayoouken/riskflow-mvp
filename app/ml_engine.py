import joblib
import osimport numpy as np
from sklearn.ensemble import IsolationForest

class FraudDetector:
    def __init__(self):
        self.model_path = "/code/app/model_v1.pkl"
        self.clf = None
        self.carregar_modelo()

    def treinar_inicial(self):
        #Dados pra inicializar o modelo
        #(1) normal (-1) fraude
        X = [[10.0], [20.0], [15.0], [10.0]. [50000.0]]

        self.clf = IsolationForest(random_state=42)
        self.clf.fit(X)


        #Salvar pra n treinar toda hora
        joblib.dump(self.clf, self.model_path)
        print(f"Modelo treinado e salvo com sucesso")

    def carregar_modelos(self):
        if os.path.exists(self.model_path):
            self.clf = joblib.load(self.model_path)
        else:
            print("Nenhum modelo achado, treinando um novo")
            self.treinar_inicial()

    def predict(self, valor):
        #Isolation Forest precisa de array 2d
        dado = np.array([[valor]])

        #(-1) anomalia (1) normal
        predicao = self.clf.predict(dado)[0]

        #converte p bool: True se for -1(fraude)
        return True if predicao == -1 else False