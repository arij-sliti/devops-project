FROM ubuntu:22.04

#Éviter les interactions lors de l'installation
ENV DEBIAN_FRONTEND=noninteractive

#Installation de Python et des outils nécessaires
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

#Définir le dossier de travail
WORKDIR /app

#Copier les fichiers du projet
COPY requirements.txt .
COPY main.py .
COPY model.onnx .
#Installation des dépendances Python
RUN pip3 install --no-cache-dir -r requirements.txt

#Exposer le port pour FastAPI
EXPOSE 8000

#Commande pour lancer l'API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"] 
