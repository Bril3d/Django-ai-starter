
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for postgres
RUN apt-get update && apt-get install -y libpq-dev gcc

# Install python dependencies directly (simplified for starter)
RUN pip install --no-cache-dir \
    django \
    djangorestframework \
    djangorestframework-simplejwt \
    openai \
    stripe \
    django-cors-headers \
    python-dotenv \
    gunicorn \
    uvicorn \
    psycopg2-binary \
    google-generativeai

COPY . .

CMD ["gunicorn", "core.wsgi:application", "--bind", "0.0.0.0:8000"]
