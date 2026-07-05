from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from app.predict import model_service
import uvicorn

# Esquema de validación de datos de entrada usando Pydantic
class ClienteDataInput(BaseModel):
    edad: int = Field(..., ge=18, le=100, description="Edad del cliente en años", example=35)
    antiguedad_meses: int = Field(..., ge=0, description="Meses que lleva el cliente en la cartera", example=14)
    monto_consumo: float = Field(..., ge=0.0, description="Monto promedio de consumo mensual", example=1550.50)

# Inicializar la aplicación FastAPI
app = FastAPI(
    title="API de Retención y Analítica de Cartera Activa",
    description="Servicio predictivo de MLOps para evaluar el riesgo de abandono de clientes según consumo y edad.",
    version="1.0.0"
)

# Evento de inicialización al levantar el servidor
@app.on_event("startup")
def startup_event():
    model_service.load_model()

@app.get("/health", status_code=status.HTTP_200_OK, tags=["Monitoreo"])
def health_check():
    """Endpoint para verificar el estado de la API y la conexión al modelo"""
    model = model_service.load_model()
    status_model = "Ready" if model is not None else "Not Loaded"
    return {
        "status": "Healthy",
        "api_version": "1.0.0",
        "mlflow_model_status": status_model
    }

@app.post("/predict", status_code=status.HTTP_200_OK, tags=["Inferencia"])
def predict_retencion(payload: ClienteDataInput):
    """
    Endpoint para predecir el comportamiento del cliente.
    - **prediccion_abandono**: 1 si tiene alto riesgo de abandonar la cartera, 0 si se mantendrá activo.
    - **probabilidad_abandono**: Score exacto de riesgo (0 a 1).
    """
    try:
        input_data = payload.dict()
        resultado = model_service.predict(input_data)
        return {
            "status": "Success",
            "data_ingresada": input_data,
            "resultado": {
                "prediccion_abandono": resultado["prediction"],
                "probabilidad_abandono": resultado["probability_churn"],
                "estrategia_sugerida": "Acción Comercial Inmediata (Retención)" if resultado["prediction"] == 1 else "Mantener Fidelización"
            },
            "backend": resultado["source"]
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno en el servidor predictivo: {str(e)}"
        )

if __name__ == "__main__":
    # Permite ejecutarlo directo desde la terminal si fuera necesario
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
