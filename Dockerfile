# 1. Usar una imagen oficial de Python liviana y estable
FROM python:3.10-slim

# 2. Establecer el directorio de trabajo dentro del contenedor
WORKDIR /workspace

# 3. Instalar herramientas del sistema necesarias para compilar ciertas librerías si fuera necesario
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Copiar primero el archivo de requerimientos para aprovechar la caché de capas de Docker
COPY requirements.txt .

# 5. Instalar las dependencias de Python sin guardar caché para reducir el tamaño de la imagen
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copiar el código fuente de la aplicación y la configuración general
COPY ./app ./app
COPY ./config ./config

# 7. Informar el puerto en el que escuchará el contenedor
EXPOSE 8000

# 8. Variable de entorno para asegurar que los logs de Python se muestren en tiempo real
ENV PYTHONUNBUFFERED=1

# 9. Comando por defecto para arrancar la API con Uvicorn de forma externa
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
