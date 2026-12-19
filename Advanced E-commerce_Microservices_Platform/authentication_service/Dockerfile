FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy only the service code (not product_service/, terraform/ or scripts)
COPY main.py /app/

# Run as an unprivileged user
RUN useradd --system --uid 10001 --no-create-home appuser
USER appuser

# SECRET_KEY must be provided at runtime, e.g. docker run -e SECRET_KEY=...
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
