# Imagen base de Python
FROM python:3.10-slim

# Crear directorio de trabajo
WORKDIR /app

# Copiar e instalar dependencias primero para aprovechar la caché
COPY app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copiar el código de la aplicación
COPY app/ /app/

# Variable de entorno para la API key (se puede pasar en docker-compose o con docker run)
ENV OPENAI_API_KEY=""

# Exponer el puerto del contenedor
EXPOSE 5000

# Comando para ejecutar la app
CMD ["python", "main.py"]
