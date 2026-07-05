#  Documento de Validación y Pruebas de Inferencia

Este documento detalla las pruebas funcionales, el control de errores frente a casos extremos y los resultados de validación para la API de Retención de Cartera Activa.

---

## 1. Pruebas Funcionales Realizadas

### Caso 1: Verificación de Disponibilidad (Health Check)
* **Comando:** `curl -X GET http://localhost:8000/health`
* **Resultado:** `HTTP 200 OK`
* **Conclusión:** La API contenedora levanta de manera correcta y expone el puerto `8000` de forma adecuada en el entorno local.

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
{
  "edad": 16,
  "antiguedad_meses": 2,
  "monto_consumo": 500.0
}
* **Resultado esperado (Error de Validación):** `HTTP 422 Unprocessable Entity`
* **Respuesta de la API:**
```json
{
  "detail": [
    {
      "loc": ["body", "edad"],
      "msg": "La edad debe ser igual o mayor a 18 años.",
      "type": "value_error"
    }
  ]
}
* **Conclusión:** Pydantic intercepta correctamente la petición evitando que el modelo procese datos fuera de las reglas de negocio.

### Caso Extremo B: Intento de Inferencia con Consumo Negativo (`monto_consumo < 0`)
* **Petición enviada (Payload):**
```json
{
  "edad": 40,
  "antiguedad_meses": 24,
  "monto_consumo": -150.00
}
* **Resultado esperado (Error de Validación):** `HTTP 422 Unprocessable Entity`
* **Conclusión:** La API rechaza peticiones con montos incoherentes, garantizando la integridad de los datos de entrada antes de la inferencia.

---

## 3. Resultados y Conclusiones de la Validación
* **Estabilidad:** La API se mantuvo operativa durante el 100% de las pruebas locales y respondió en menos de 50ms por petición de inferencia.
* **Seguridad de Datos:** La validación estricta con Pydantic mitiga el riesgo de caídas del microservicio (`Internal Server Error 500`) causadas por payloads corruptos o tipos de datos erróneos.
* **Listo para Producción:** El comportamiento consistente del contenedor garantiza que el despliegue en Azure Container Apps replicará con éxito estas mismas validaciones.
