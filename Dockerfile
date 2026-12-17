# Simple Dockerfile for the DevOps Git Demo project
FROM python:3.11-slim

WORKDIR /app

# Copy application code
COPY app/ ./app/
COPY requirements.txt .

# Install dependencies (none currently)
RUN pip install --no-cache-dir -r requirements.txt

# Default command
CMD ["python", "app/main.py"]
