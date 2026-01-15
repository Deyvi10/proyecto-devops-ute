# 1. Usar una imagen base de Python ligera
FROM python:3.9-slim

# 2. Establecer el directorio de trabajo
WORKDIR /app

# 3. Copiar los archivos de requisitos e instalarlos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiar el resto del código
COPY . .

# 5. Exponer el puerto 5000
EXPOSE 5000

# 6. Comando para iniciar la app
CMD ["python", "app.py"]