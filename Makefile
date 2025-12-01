.PHONY: install install-dev test lint format run clean help

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install package
	pip install -e .

install-dev: ## Install package with development dependencies
	pip install -e ".[dev]"

test: ## Run tests
	pytest

lint: ## Run linter
	ruff check .
	mypy zektra_crypto_assistant

format: ## Format code
	black .
	ruff check --fix .

run: ## Run FastAPI server
	uvicorn zektra_crypto_assistant.api:app --host 0.0.0.0 --port 8000 --reload

run-prod: ## Run FastAPI server in production mode
	uvicorn zektra_crypto_assistant.api:app --host 0.0.0.0 --port 8000

clean: ## Clean build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete


