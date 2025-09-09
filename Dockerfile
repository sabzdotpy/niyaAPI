# syntax=docker/dockerfile:1

FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt ./
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Copy project
COPY . .

# Expose port (default Django port, change if needed)
EXPOSE 8000

# Set environment variable for production
ENV DJANGO_SETTINGS_MODULE=niyabackend.settings

# Start the app using Gunicorn with the WSGI app
CMD ["gunicorn", "niyabackend.wsgi:app", "--bind", "0.0.0.0:8000", "--workers", "3"]