"""Example of Solana market analysis using Zektra Crypto Assistant with DeepSeek."""

from zektra_crypto_assistant import CryptoAssistant

# Initialize assistant
assistant = CryptoAssistant()

# Analyze Solana market
print("Analyzing Solana (SOL) market (24h)...")
response = assistant.analyze_market("SOL", timeframe="24h")
print(f"\nAnalysis:\n{response.answer}\n")
print(f"Model used: {response.model_used}\n")

# Ask specific Solana-related questions
print("Asking about Solana ecosystem...")
response = assistant.ask(
    question="What are the key factors affecting Solana's price and ecosystem growth?",
    context="crypto_market"
)
print(f"\nAnswer:\n{response.answer}\n")

# Analyze Solana DeFi ecosystem
print("Analyzing Solana DeFi ecosystem...")
response = assistant.ask(
    question="What are the major DeFi protocols and trends on Solana blockchain?",
    context="defi"
)
print(f"\nAnswer:\n{response.answer}\n")

# Get Solana technical analysis
print("Getting Solana technical analysis...")
response = assistant.ask(
    question="Provide a technical analysis of Solana including network activity, transaction volume, and key metrics.",
    context="crypto_market"
)
print(f"\nAnswer:\n{response.answer}\n")


