FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libsqlite3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Ensure database exists (will be overwritten by volume mount in production)
RUN mkdir -p /app/data

# Set environment
ENV PYTHONPATH=/app
ENV PORT=8000

EXPOSE 8000

# Run with uvicorn
CMD ["bash", "-c", "if [ ! -f /app/data/membership.db ]; then cp /app/membership.db /app/data/; fi && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
