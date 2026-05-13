# FastAPI DevOps Lab

A beginner-friendly university DevOps lab project that demonstrates how to build a small FastAPI API, containerize it with Docker, and publish the Docker image automatically to DockerHub using GitHub Actions.

## Project Overview

This project contains a simple FastAPI application with two endpoints:

- `GET /` returns a pipeline status message.
- `GET /health` returns a health check response.

The application runs with Uvicorn on host `0.0.0.0` and port `8000`.

## Technologies Used

- Python 3.11
- FastAPI
- Uvicorn
- Docker
- GitHub Actions
- DockerHub

## Folder Structure

```text
fastapi-devops-lab/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   └── main.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
└── requirements.txt
```

## API Endpoints

### Root Endpoint

```http
GET /
```

Response:

```json
{
  "message": "FastAPI CI/CD Pipeline Running"
}
```

### Health Check Endpoint

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

## Run Locally

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start FastAPI

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open the application:

- API root: `http://localhost:8000/`
- Health check: `http://localhost:8000/health`
- Swagger UI: `http://localhost:8000/docs`

## Docker Usage

### Build the Docker image locally

```bash
docker build -t fastapi-devops-lab .
```

### Run the Docker container locally

```bash
docker run -p 8000:8000 fastapi-devops-lab
```

Then test:

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
```

## GitHub Actions CI/CD

The workflow file is located at:

```text
.github/workflows/ci.yml
```

The workflow runs automatically on every push to the GitHub repository.

It performs these steps:

1. Checks out the repository.
2. Sets up Docker Buildx.
3. Logs in to DockerHub using GitHub Secrets.
4. Builds the Docker image.
5. Pushes the image to DockerHub.

The Docker image is pushed using this tag:

```text
${{ secrets.DOCKER_USERNAME }}/fastapi-devops-lab:latest
```

No DockerHub credentials are stored in the repository.

## Configure GitHub Secrets

Before pushing the project, create a DockerHub account and generate a DockerHub access token.

In your GitHub repository:

1. Go to `Settings`.
2. Go to `Secrets and variables`.
3. Select `Actions`.
4. Click `New repository secret`.
5. Add these secrets:

```text
DOCKER_USERNAME
DOCKER_PASSWORD
```

Use your DockerHub username for `DOCKER_USERNAME`.

Use a DockerHub access token for `DOCKER_PASSWORD`. Do not use hardcoded credentials in the workflow file.

## DockerHub Integration

After the GitHub Secrets are configured, every push to GitHub starts the CI/CD workflow.

If the workflow succeeds, DockerHub will contain the latest image:

```text
your-dockerhub-username/fastapi-devops-lab:latest
```

You can pull it with:

```bash
docker pull your-dockerhub-username/fastapi-devops-lab:latest
```

And run it with:

```bash
docker run -p 8000:8000 your-dockerhub-username/fastapi-devops-lab:latest
```

## Git Commands

Initialize Git:

```bash
git init
git add .
git commit -m "Initial FastAPI DevOps lab project"
```

Connect to a GitHub repository:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/fastapi-devops-lab.git
git push -u origin main
```

After pushing, open the `Actions` tab in GitHub and confirm the workflow run completes successfully.

## Verification Checklist

- [ ] Repository contains `.github/workflows/ci.yml`.
- [ ] Workflow triggers automatically on every push.
- [ ] Docker image builds successfully.
- [ ] Docker image pushes automatically to DockerHub.
- [ ] DockerHub credentials are stored only as GitHub Secrets.
- [ ] No credentials are hardcoded in the repository.
- [ ] GitHub Actions shows at least one successful green run.
