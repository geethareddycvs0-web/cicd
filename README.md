# 🚀 DevOps Project 1: CI/CD Pipeline with GitHub Actions + Docker

[![CI/CD Pipeline](https://github.com/YOUR_USERNAME/devops-project1-cicd/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/YOUR_USERNAME/devops-project1-cicd/actions/workflows/ci-cd.yml)
[![Docker Pulls](https://img.shields.io/docker/pulls/YOUR_DOCKERHUB_USERNAME/devops-cicd-demo)](https://hub.docker.com/r/YOUR_DOCKERHUB_USERNAME/devops-cicd-demo)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A production-grade **Python Flask web application** with a complete **CI/CD pipeline** using **GitHub Actions** and **Docker**. This project demonstrates DevOps best practices including automated testing, linting, containerization, and image registry management.

---

## 📐 Architecture Overview

```
Code Push → GitHub Actions Triggered
     │
     ├── Job 1: Lint (flake8)
     │         └── Check code style and quality
     │
     ├── Job 2: Test (pytest)
     │         └── Run unit tests with coverage report
     │
     └── Job 3: Docker Build & Push  ← (only on main branch)
               ├── Build multi-stage Docker image
               ├── Push to DockerHub with multiple tags
               └── Generate build summary
```

## 🗂️ Project Structure

```
devops-project1-cicd/
├── app/
│   ├── __init__.py          # App factory function
│   └── routes.py            # Flask route definitions
├── tests/
│   ├── __init__.py
│   └── test_app.py          # Unit tests (pytest)
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # GitHub Actions pipeline
├── app.py                   # Application entry point
├── Dockerfile               # Multi-stage production Docker build
├── .dockerignore            # Docker build context filter
├── .gitignore               # Git ignore rules
├── .env.example             # Environment variable template
├── Makefile                 # Local development shortcuts
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 + Flask | Web application framework |
| pytest + pytest-cov | Unit testing & coverage |
| flake8 | Code linting |
| Docker (multi-stage) | Containerization |
| Gunicorn | Production WSGI server |
| GitHub Actions | CI/CD automation |
| DockerHub | Container image registry |

---

## 🧠 Key DevOps Concepts Learned

- **CI/CD Pipeline**: Automated build → test → deploy workflow
- **Multi-stage Docker builds**: Separate build and production environments for smaller, secure images
- **Non-root container user**: Security best practice
- **GitHub Actions jobs & needs**: Sequential job dependencies
- **Docker layer caching**: Faster CI builds
- **Image tagging strategies**: `latest`, branch name, git SHA
- **Secrets management**: Using GitHub Secrets for credentials
- **Code quality gates**: Linting before tests, tests before deploy

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- Python 3.11+
- Docker Desktop
- Make

### 1. Clone and Setup
```bash
git clone https://github.com/YOUR_USERNAME/devops-project1-cicd.git
cd devops-project1-cicd

# Copy environment file
cp .env.example .env

# Install dependencies
make install
```

### 2. Run Locally (Flask)
```bash
make run
# App available at http://localhost:5000
```

### 3. Run Tests
```bash
make test
```

### 4. Run Linter
```bash
make lint
```

---

## 🐳 Docker Usage

### Build the Image
```bash
make docker-build
```

### Run the Container
```bash
make docker-run
# App available at http://localhost:5000
```

### Check Logs
```bash
make docker-logs
```

### Stop the Container
```bash
make docker-stop
```

### Pull from DockerHub (after CI/CD push)
```bash
docker pull YOUR_DOCKERHUB_USERNAME/devops-cicd-demo:latest
docker run -p 5000:5000 YOUR_DOCKERHUB_USERNAME/devops-cicd-demo:latest
```

---

## 🌐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Welcome message and app status |
| `/health` | GET | Health check with timestamp and Python version |
| `/api/info` | GET | App metadata, tech stack, DevOps skills |

### Example Responses

**`GET /`**
```json
{
  "message": "Welcome to Geetha's DevOps CI/CD Demo App 🚀",
  "status": "running",
  "version": "1.0.0"
}
```

**`GET /health`**
```json
{
  "status": "healthy",
  "timestamp": "2025-03-10T15:30:00Z",
  "python_version": "3.11.0",
  "platform": "Linux"
}
```

**`GET /api/info`**
```json
{
  "app": "devops-cicd-demo",
  "author": "Geetha Chinthamreddy",
  "tech_stack": ["Python", "Flask", "Docker", "GitHub Actions"],
  "devops_skills": ["CI/CD", "Containerization", "Automated Testing", "Image Registry"]
}
```

---

## 🔧 Setting Up the CI/CD Pipeline

### Step 1: Fork / Create GitHub Repository
```bash
git init
git remote add origin https://github.com/YOUR_USERNAME/devops-project1-cicd.git
```

### Step 2: Create DockerHub Account & Access Token
1. Go to [hub.docker.com](https://hub.docker.com)
2. Create an account (free)
3. Go to **Account Settings → Security → New Access Token**
4. Name it `github-actions` and copy the token

### Step 3: Add GitHub Secrets
In your GitHub repo → **Settings → Secrets and variables → Actions → New repository secret**:

| Secret Name | Value |
|-------------|-------|
| `DOCKERHUB_USERNAME` | Your DockerHub username |
| `DOCKERHUB_TOKEN` | The access token from Step 2 |

### Step 4: Push Code (Triggers CI/CD)
```bash
git add .
git commit -m "feat: initial CI/CD pipeline setup"
git push origin main
```

### Step 5: Watch the Pipeline
Go to your GitHub repo → **Actions tab** to see the pipeline running! ✅

---

## 📊 CI/CD Pipeline Jobs Explained

### Job 1: Lint 🔍
- Checks code style using `flake8`
- Fails if there are style violations
- Runs on every push and pull request

### Job 2: Test ✅
- Runs all unit tests using `pytest`
- Generates a coverage report (uploads as artifact)
- Only runs if lint passes (`needs: lint`)

### Job 3: Docker Build & Push 🐳
- Builds a multi-stage Docker image
- Pushes to DockerHub with tags: `latest`, branch name, git SHA
- Only runs on pushes to `main` (not PRs)
- Uses GitHub Actions cache for faster builds

---

## ✅ All Make Commands

```bash
make help          # Show all available commands
make install       # Install Python dependencies
make test          # Run tests with coverage
make lint          # Run flake8 linter
make run           # Run Flask locally
make docker-build  # Build Docker image
make docker-run    # Run container locally
make docker-logs   # Tail container logs
make docker-stop   # Stop and remove container
make clean         # Remove build artifacts
```

---

## 📄 License

MIT License — feel free to use this as a template for your own projects.

---

## 👩‍💻 Author

**Geetha Chinthamreddy**  
Data Engineer → DevOps Engineer  
[LinkedIn](https://linkedin.com/in/YOUR_LINKEDIN) | [GitHub](https://github.com/YOUR_USERNAME)
