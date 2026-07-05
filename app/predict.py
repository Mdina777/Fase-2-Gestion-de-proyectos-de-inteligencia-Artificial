import os
import yaml
import mlflow.pyfunc
import pandas as pd
import logging

# Configurar logs para el monitoreo en consola
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ModelLoader:
    def __init__(self):
        self.model = None
        self.config = self._load_config()
        self._init_mlflow()

    def _load_config(self):
        # Localiza el archivo config.yaml subiendo un nivel desde la carpeta app
        config_path = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)

    def _init_mlflow(self):
        # Configurar la URI de tracking desde el archivo de configuración
        tracking_uri = self.config['mlflow']['tracking_uri']
        mlflow.set_tracking_uri(tracking_uri)
        logger.info(f"MLflow Tracking URI configurada en: {tracking_uri}")

    def load_model(self):
        """Carga el modelo registrado en MLflow en el stage especificado (Production)"""
        if self.model is None:
            model_name = self.config['mlflow']['model_name']
            model_stage = self.config['mlflow']['model_stage']
            model_uri = f"models://{model_name}/{model_stage}"
            
            try:
                logger.info(f"Intentando cargar modelo desde el registro: {model_uri}...")
                self.model = mlflow.pyfunc.load_model(model_uri)
                logger.info("Modelo de MLflow cargado exitosamente en memoria.")
            except Exception as e:
                logger.error(f"Error al conectar con MLflow o cargar el modelo: {str(e)}")
                logger.warning("Levantando modo de contingencia (Mock Rules Engine) para desarrollo local.")
                self.model = "MOCK"
        return self.model

    def predict(self, data_dict: dict) -> dict:
        """Transforma los datos de entrada a DataFrame y ejecuta la inferencia"""
        model = self.load_model()
        df = pd.DataFrame([data_dict])
        
        if model == "MOCK":
            # Lógica simulada de negocio si MLflow está apagado en local
            # Relación: Mayor edad y menor consumo mensual -> Mayor riesgo de Churn
            score = 0.15 if data_dict['monto_consumo'] > 2000 else 0.65
            prediction = 1 if score > 0.5 else 0
            return {"prediction": prediction, "probability_churn": score, "source": "Mock_Rules_Engine"}
        
        # Inferencia real usando el modelo de MLflow cargado
        try:
            if hasattr(model._model_impl, "predict_proba"):
                prob = model._model_impl.predict_proba(df)[0][1] # Clase 1 = Abandono
                prediction = 1 if prob > 0.5 else 0
            else:
                prediction = int(model.predict(df)[0])
                prob = 1.0 if prediction == 1 else 0.0
                
            return {
                "prediction": prediction,
                "probability_churn": float(prob),
                "source": "MLflow_Registry"
            }
        except Exception as e:
            logger.error(f"Error durante la inferencia en el modelo: {str(e)}")
            raise e

# Instancia global reutilizable para la API
model_service = ModelLoader()
