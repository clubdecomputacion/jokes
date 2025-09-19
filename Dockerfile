# Imagen base de Python
FROM python:3.11-slim

# Configuración de directorio de trabajo
WORKDIR /app

# Copiar dependencias
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto de archivos al contenedor
COPY . .

# Exponer el puerto de Flask
EXPOSE 5000

# Comando por defecto
CMD ["python", "app.py"]
