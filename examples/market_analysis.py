"""Example of market analysis using Zektra Crypto Assistant with DeepSeek."""

from zektra_crypto_assistant import CryptoAssistant

# Initialize assistant
assistant = CryptoAssistant()

# Analyze Bitcoin market
print("Analyzing Bitcoin market (24h)...")
response = assistant.analyze_market("BTC", timeframe="24h")
print(f"\nAnalysis:\n{response.answer}\n")
print(f"Model used: {response.model_used}\n")

# Analyze Ethereum market
print("Analyzing Ethereum market (7d)...")
response = assistant.analyze_market("ETH", timeframe="7d")
print(f"\nAnalysis:\n{response.answer}\n")


