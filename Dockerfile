# Use an official lightweight Python image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy and install dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Cloud Run expects the app to listen on port 8080
EXPOSE 8080

# Run with gunicorn for production-grade serving
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
