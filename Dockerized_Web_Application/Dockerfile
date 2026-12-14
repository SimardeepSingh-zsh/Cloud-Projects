# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container to /app
WORKDIR /app

# Install any needed packages specified in requirements.txt
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY main.py /app/

# Run as an unprivileged user (it needs to write the SQLite file in /app/instance)
RUN useradd --system --uid 10001 --no-create-home appuser \
    && mkdir -p /app/instance && chown appuser /app/instance
USER appuser

# Non-root processes cannot bind to port 80, so listen on 8080
ENV PORT=8080
EXPOSE 8080

# Run main.py when the container launches
CMD ["python", "main.py"]
