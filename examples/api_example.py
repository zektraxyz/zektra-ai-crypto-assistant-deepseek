"""Example of using the FastAPI crypto assistant API - DeepSeek."""

import requests

# API base URL
BASE_URL = "http://localhost:8000"

# Test health endpoint
print("Testing health endpoint...")
response = requests.get(f"{BASE_URL}/health")
print(f"Health: {response.json()}\n")

# Ask a question
print("Asking a question...")
response = requests.post(
    f"{BASE_URL}/ask",
    json={
        "question": "What is Bitcoin?",
        "context": "education",
    },
)
result = response.json()
print(f"Question: What is Bitcoin?")
print(f"Answer: {result['answer'][:200]}...\n")
print(f"Model used: {result.get('model_used', 'N/A')}\n")

# Analyze market
print("Analyzing Bitcoin market...")
response = requests.post(
    f"{BASE_URL}/market/analyze",
    json={
        "symbol": "BTC",
        "timeframe": "24h",
    },
)
result = response.json()
print(f"Market Analysis: {result['answer'][:200]}...\n")

# Analyze portfolio
print("Analyzing portfolio...")
response = requests.post(
    f"{BASE_URL}/portfolio/analyze",
    json={
        "holdings": {
            "BTC": 0.5,
            "ETH": 2.0,
            "SOL": 10.0,
        }
    },
)
result = response.json()
print(f"Portfolio Analysis: {result['answer'][:200]}...\n")

# Explain a concept
print("Explaining DeFi...")
response = requests.post(
    f"{BASE_URL}/explain",
    json={
        "concept": "DeFi",
    },
)
result = response.json()
print(f"Explanation: {result['answer'][:200]}...\n")

# Get model info
print("Getting model information...")
response = requests.get(f"{BASE_URL}/models")
models = response.json()
print(f"Available models: {models}\n")


