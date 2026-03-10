.PHONY: help install test lint run docker-build docker-run docker-stop clean

# Variables
IMAGE_NAME=devops-cicd-demo
CONTAINER_NAME=cicd-demo-container
PORT=5000

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install Python dependencies
	pip install -r requirements.txt

test: ## Run pytest with coverage
	pytest tests/ -v --cov=app --cov-report=term-missing

lint: ## Run flake8 linter
	flake8 app.py app/ --max-line-length=120 --ignore=E501,W503

run: ## Run Flask app locally
	python3 wsgi.py

docker-build: ## Build Docker image
	docker build -t $(IMAGE_NAME):latest .

docker-run: ## Run Docker container locally
	docker run -d --name $(CONTAINER_NAME) -p $(PORT):5000 $(IMAGE_NAME):latest
	@echo "App running at http://localhost:$(PORT)"

docker-stop: ## Stop and remove Docker container
	docker stop $(CONTAINER_NAME) || true
	docker rm $(CONTAINER_NAME) || true

docker-logs: ## Show logs from running container
	docker logs -f $(CONTAINER_NAME)

clean: ## Remove Python build artifacts
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache .coverage coverage.xml htmlcov
