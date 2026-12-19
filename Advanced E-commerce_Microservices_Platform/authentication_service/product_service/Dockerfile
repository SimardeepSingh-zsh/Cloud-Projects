FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py /app/

# Run as an unprivileged user that can write the SQLite database in /app/instance
RUN useradd --system --uid 10001 --no-create-home appuser \
    && mkdir -p /app/instance && chown appuser /app/instance
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
