# 🧪 Documento de Validación y Pruebas de Inferencia

Este documento detalla las pruebas funcionales, el control de errores frente a casos extremos y los resultados de validación para la API de Retención de Cartera Activa.

---

## 1. Pruebas Funcionales Realizadas

### Caso 1: Verificación de Disponibilidad (Health Check)
* **Comando:** `curl -X GET http://localhost:8000/health`
* **Resultado:** `HTTP 200 OK`
* **Conclusión:** La API contenerizada levanta de manera correcta y expone el puerto `8000` de forma adecuada en el entorno local.

### Caso 2: Simulación de Cliente en Riesgo (Inferencia Normal)
* **Entrada enviada:** Edad: 35, Antigüedad: 14 meses, Consumo: $1550.50
* **Resultado:** Predicción de abandono = `1` (Riesgo Alto), Probabilidad = `0.65`.
* **Estrategia Asignada:** Acción Comercial Inmediata (Retención).

---

## 2. Casos Extremos Evaluados (Control de Errores con Pydantic)

Para asegurar que la API sea robusta ante datos atípicos o inconsistentes con las reglas de negocio, se validaron los siguientes escenarios extremos:

### Caso Extremo A: Registro de Clientes Menores de Edad (`edad < 18`)
* **Petición enviada (Payload):**
  ```json
  {"edad": 16, "antiguedad_meses": 2, "monto_consumo": 500.0}
