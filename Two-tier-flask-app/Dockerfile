# Use an official Python runtime as the base image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# install required packages for system
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc default-libmysqlclient-dev pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements file into the container
COPY requirements.txt .

# Install app dependencies (Flask-MySQLdb pulls in mysqlclient)
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Run as an unprivileged user
RUN useradd --system --uid 10001 --no-create-home appuser
USER appuser

EXPOSE 5000

# Specify the command to run your application
CMD ["python", "app.py"]
