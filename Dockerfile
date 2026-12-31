# syntax=docker/dockerfile:1

# Même version de Python que dans le pipeline GitHub Actions (.github/workflows/main.yml)
FROM python:3.15-slim

# Bonnes pratiques Python en conteneur
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# On copie uniquement requirements.txt d'abord pour profiter du cache Docker :
# les dépendances ne sont réinstallées que si ce fichier change.
COPY requirements.txt ./

# Installation des dépendances avec vérification des hashes (comme dans la CI)
RUN python -m pip install --require-hashes --only-binary=:all: -r requirements.txt

# Utilisateur non-root pour ne pas exécuter le conteneur en root
RUN useradd --create-home --shell /usr/sbin/nologin appuser \
    && chown appuser:appuser /app

# Code de l'application et tests
COPY --chown=appuser:appuser main.py ./
COPY --chown=appuser:appuser tests ./tests

# Port exposé par l'application (voir main.py)
EXPOSE 8000

USER appuser

# Commande par défaut : exécute le programme la possiblilité 
CMD ["python", "main.py"]
