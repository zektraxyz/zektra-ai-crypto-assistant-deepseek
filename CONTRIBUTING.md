# Contributing to Zektra AI Crypto Assistant - DeepSeek

Thank you for your interest in contributing to Zektra AI Crypto Assistant! This document provides guidelines and instructions for contributing.

## Development Setup

1. Fork and clone the repository:

```bash
git clone https://github.com/zektraxyz/zektra-ai-crypto-assistant-deepseek.git
cd zektra-ai-crypto-assistant-deepseek
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:

```bash
make install-dev
# Or: pip install -e ".[dev]"
```

4. Copy environment file:

```bash
cp env.example .env
# Edit .env with your DeepSeek API key
```

## Code Style

We use:

- **Black** for code formatting
- **Ruff** for linting
- **mypy** for type checking

Before committing:

```bash
make format
# Or manually:
black .
ruff check --fix .
mypy zektra_crypto_assistant
```

## Testing

Run tests:

```bash
make test
# Or: pytest
```

With coverage:

```bash
pytest --cov=zektra_crypto_assistant --cov-report=html
```

## Running the API

Start the FastAPI server:

```bash
make run
# Or: uvicorn zektra_crypto_assistant.api:app --host 0.0.0.0 --port 8000 --reload
```

## Pull Request Process

1. Create a feature branch from `main`
2. Make your changes
3. Add tests if applicable
4. Ensure all tests pass (`make test`)
5. Format code (`make format`)
6. Update documentation if needed
7. Submit a pull request

## Versioning

We follow semantic versioning (SemVer):

- **MAJOR** version for incompatible API changes
- **MINOR** version for new functionality in a backward compatible manner
- **PATCH** version for backward compatible bug fixes

Current version: **0.1.0-beta**

## Questions?

Open an issue or reach out:
- Website: https://zektra.xyz
- GitHub Issues: https://github.com/zektraxyz/zektra-ai-crypto-assistant-deepseek/issues


