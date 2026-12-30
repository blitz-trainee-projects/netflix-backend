# Zelfde Python-versie als in je .venv (3.14); slim is een kleine variant.
FROM python:3.14-slim

WORKDIR /code

# Eerst alleen de requirements: deze laag blijft in de cache zolang het bestand niet verandert.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Daarna pas de code.
COPY ./app ./app

EXPOSE 8000

# Proxy-headers: het echte IP-adres van de gebruiker komt uit X-Forwarded-For (nodig voor de rate limit).
CMD ["fastapi", "run", "app/main.py", "--port", "8000", "--proxy-headers"]
