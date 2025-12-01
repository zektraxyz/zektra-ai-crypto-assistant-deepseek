# Zektra AI Crypto Assistant - DeepSeek

**Version:** 0.1.0-beta  
**Status:** Beta - Development

An AI-powered crypto assistant built on DeepSeek AI, providing intelligent insights, analysis, and assistance for cryptocurrency and blockchain-related queries.

## Features

- 🤖 **DeepSeek AI Integration**: Powered by DeepSeek API (DeepSeek Chat, DeepSeek Coder)
- 💰 **Crypto Market Analysis**: Real-time cryptocurrency data and insights
- 📊 **Blockchain Intelligence**: Deep analysis of blockchain transactions and trends
- 🔐 **Secure & Private**: Enterprise-grade security
- 🚀 **Production Ready**: Built for reliability and scale
- 🌐 **FastAPI REST API**: Ready-to-use REST API for easy integration

## Installation

```bash
pip install zektra-ai-crypto-assistant-deepseek
```

Or install from source:

```bash
git clone https://github.com/zektraxyz/zektra-ai-crypto-assistant-deepseek.git
cd zektra-ai-crypto-assistant-deepseek
pip install -e .
```

## Quick Start

### Basic Usage

```python
from zektra_crypto_assistant import CryptoAssistant

# Initialize assistant
assistant = CryptoAssistant()

# Ask crypto-related questions
response = assistant.ask(
    question="What is the current trend of Bitcoin?",
    context="crypto_market"
)

print(response.answer)
```

### With DeepSeek Configuration

```python
from zektra_crypto_assistant import CryptoAssistant, DeepSeekConfig

# Create custom config
config = DeepSeekConfig(
    api_key="your-deepseek-api-key",
    base_url="https://api.deepseek.com",
    model="deepseek-chat"
)

assistant = CryptoAssistant(config=config)

# Get crypto analysis
analysis = assistant.analyze_market(
    symbol="BTC",
    timeframe="24h"
)
```

## Supported Models

DeepSeek supports multiple models:

- ✅ **DeepSeek Chat** - General purpose conversational AI
- ✅ **DeepSeek Coder** - Code-focused AI model
- 🔄 **More models** - As DeepSeek adds new models

## Supported Features

- ✅ **Crypto Market Analysis** - Real-time market insights
- ✅ **Blockchain Transaction Analysis** - Deep dive into blockchain data
- ✅ **Portfolio Recommendations** - AI-powered investment insights
- ✅ **Risk Assessment** - Evaluate crypto investment risks
- 🔄 **Trading Signals** - Coming soon
- 🔄 **DeFi Analysis** - Coming soon

## Configuration

Create a `.env` file or set environment variables:

```env
# DeepSeek Configuration
DEEPSEEK_API_KEY=your-deepseek-api-key
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat

# Model Parameters
MAX_TOKENS=2000
TEMPERATURE=0.7
TOP_P=0.9

# Optional: Crypto Data APIs
COINMARKETCAP_API_KEY=your-coinmarketcap-key
COINGECKO_API_KEY=your-coingecko-key
```

## FastAPI REST API

The package includes a FastAPI application for easy API access:

### Start the API Server

```bash
# Using Makefile
make run

# Or using uvicorn directly
uvicorn zektra_crypto_assistant.api:app --host 0.0.0.0 --port 8000

# Or using Python
python -m zektra_crypto_assistant.api

# Or using the run script
python run_api.py
```

### API Endpoints

- `GET /` - Root endpoint with API information
- `GET /health` - Health check endpoint
- `POST /ask` - Ask a crypto-related question
- `POST /market/analyze` - Analyze cryptocurrency market
- `POST /portfolio/analyze` - Analyze a cryptocurrency portfolio
- `POST /explain` - Explain a crypto/blockchain concept
- `GET /models` - List available DeepSeek models

### API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Example API Usage

```python
import requests

# Ask a question
response = requests.post(
    "http://localhost:8000/ask",
    json={
        "question": "What is Bitcoin?",
        "context": "education",
    }
)
print(response.json()["answer"])

# Analyze market
response = requests.post(
    "http://localhost:8000/market/analyze",
    json={
        "symbol": "BTC",
        "timeframe": "24h"
    }
)
print(response.json()["answer"])

# Analyze portfolio
response = requests.post(
    "http://localhost:8000/portfolio/analyze",
    json={
        "holdings": {"BTC": 0.5, "ETH": 2.0}
    }
)
print(response.json()["answer"])
```

## Examples

See the `examples/` directory for more usage examples:

- `basic_query.py` - Simple crypto questions
- `market_analysis.py` - Market trend analysis
- `portfolio_analysis.py` - Portfolio recommendations
- `solana_market.py` - Solana market and ecosystem analysis
- `api_example.py` - FastAPI REST API usage examples

## Development

```bash
# Install development dependencies
make install-dev

# Run tests
make test

# Run linter
make lint

# Format code
make format

# Run API server
make run
```

## Roadmap

- [x] DeepSeek integration
- [x] Basic crypto assistant functionality
- [x] FastAPI REST API
- [ ] Real-time market data integration
- [ ] Advanced portfolio analysis
- [ ] Trading signal generation
- [ ] DeFi protocol analysis
- [ ] Multi-chain support

## License

MIT License

## Support

- Website: https://zektra.xyz
- GitHub Issues: https://github.com/zektraxyz/zektra-ai-crypto-assistant-deepseek/issues


