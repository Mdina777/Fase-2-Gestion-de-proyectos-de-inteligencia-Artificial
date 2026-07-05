### Requerimientos Técnicos en Azure
* **Perfil de Cómputo:** 0.5 vCPU y 1.0 GB de Memoria RAM (mínimo optimizado para este microservicio de inferencia).
* **Variables de Entorno:** `MLFLOW_TRACKING_URI` configurada de forma segura en las propiedades del Container App.
* **Red y Seguridad:** Integración con una **Azure Virtual Network (VNet)** utilizando subredes privadas para asegurar el aislamiento de los datos de los clientes y la comunicación con el servidor de MLflow.

### Proceso de Despliegue Paso a Paso en Azure
1. **Iniciar sesión en Azure y autenticar el registro (ACR):**
   ```bash
   az login
   az acr login --name miRegistroCartera### Requerimientos Técnicos en Azure
* **Perfil de Cómputo:** 0.5 vCPU y 1.0 GB de Memoria RAM (mínimo optimizado para este microservicio de inferencia).
* **Variables de Entorno:** `MLFLOW_TRACKING_URI` configurada de forma segura en las propiedades del Container App.
* **Red y Seguridad:** Integración con una **Azure Virtual Network (VNet)** utilizando subredes privadas para asegurar el aislamiento de los datos de los clientes y la comunicación con el servidor de MLflow.

### Proceso de Despliegue Paso a Paso en Azure
1. **Iniciar sesión en Azure y autenticar el registro (ACR):**
   ```bash
   az login
   az acr login --name miRegistroCartera### 3. Evidencia de Integración (Endpoints)
* **Endpoint de Monitoreo (`GET /health`):**
  * URL: `http://localhost:8000/health`
  * Respuesta exitosa validada: `{"status": "Healthy", "api_version": "1.0.0", "mlflow_model_status": "Ready"}`
* **Endpoint de Inferencia (`POST /predict`):**
  * URL: `http://localhost:8000/predict`
  * Payload JSON utilizado para pruebas de la cartera activa:
    ```json
    {
      "edad": 35,
      "antiguedad_meses": 14,
      "monto_consumo": 1550.50
    }
    ```

---

## ☁️ 4. Manual de Despliegue en la Nube (Microsoft Azure) y Estrategia

### Estrategia de Despliegue (Arquitectura PaaS en Azure)
Para el despliegue en producción de la API de analítica de cartera, se selecciona una arquitectura basada en **Azure Container Apps** complementada con un registro privado en **Azure Container Registry (ACR)**.

* **Justificación Técnica:** Esta solución PaaS *serverless* elimina la necesidad de gestionar y parchar máquinas virtuales tradicionales (como Azure VMs). Azure Container Apps escala dinámicamente los contenedores basándose en el tráfico de solicitudes HTTP de inferencia, permitiendo incluso "escalar a cero" durante periodos de inactividad, optimizando los costos de infraestructura al máximo.

### Requerimientos Técnicos en Azure
* **Perfil de Cómputo:** 0.5 vCPU y 1.0 GB de Memoria RAM (mínimo optimizado para este microservicio de inferencia).
* **Variables de Entorno:** `MLFLOW_TRACKING_URI` configurada de forma segura en las propiedades del Container App.
* **Red y Seguridad:** Integración con una **Azure Virtual Network (VNet)** utilizando subredes privadas para asegurar el aislamiento de los datos de los clientes y la comunicación con el servidor de MLflow.

### Proceso de Despliegue Paso a Paso en Azure
1. **Iniciar sesión en Azure y autenticar el registro (ACR):**
   ```bash
   az login
   az acr login --name miRegistroCartera#  API de Analítica y Retención de la Cartera Activa

Este repositorio contiene la solución contenerizada para el despliegue del modelo predictivo enfocado en la retención y analítica de clientes, evaluando el riesgo de abandono según comportamiento de consumo y edad.

---

##  Contenedorización Funcional (Ejecución Local)

El proyecto está completamente empaquetado utilizando Docker para asegurar la portabilidad del entorno.

### 1. Construcción de la Imagen
```bash
docker build -t api-retencion:latest .
