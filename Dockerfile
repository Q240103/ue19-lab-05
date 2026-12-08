FROM python:3.12-slim

WORKDIR /usr/src/app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py ./

# Ne pas exécuter l'application en root
RUN useradd --create-home appuser
USER appuser

CMD ["python", "./app.py"]
