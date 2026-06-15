# Pwani Cloud Run App

A simple Python Flask web application containerized with Docker and deployed to Google Cloud Run.

## Endpoints

| Endpoint  | Description                                  |
| --------- | -------------------------------------------- |
| `/`       | Returns a welcome message and your name      |
| `/health` | Returns the health status of the service     |
| `/info`   | Returns the container hostname and timestamp |

## Project Structure

.
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md

## Run Locally (without Docker)

pip install -r requirements.txt
python app.py

Visit `http://localhost:8080/`

## Run Locally with Docker

# Build the image

docker build -t pwani-cloudrun-app .

# Run the container

docker run -p 8080:8080 pwani-cloudrun-app

Visit `http://localhost:8080/`

## Deploy to Google Cloud Run

### 1. Authenticate and set your project

gcloud auth login
gcloud config set project YOUR_PROJECT_ID

### 2. Enable required services (one-time setup)

gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

### 3. Build and push the container image using Cloud Build

gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/pwani-cloudrun-app

### 4. Deploy to Cloud Run

gcloud run deploy pwani-cloudrun-app \
 --image gcr.io/YOUR_PROJECT_ID/pwani-cloudrun-app \
 --platform managed \
 --region us-central1 \
 --allow-unauthenticated \
 --port 8080

## Deployment Commands Used (Summary)

gcloud auth login
gcloud config set project YOUR_PROJECT_ID
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/pwani-cloudrun-app
gcloud run deploy pwani-cloudrun-app \
 --image gcr.io/YOUR_PROJECT_ID/pwani-cloudrun-app \
 --platform managed \
 --region us-central1 \
 --allow-unauthenticated \
 --port 8080

## Live Link
https://pwani-cloudrun-app-179171557682.us-central1.run.app
