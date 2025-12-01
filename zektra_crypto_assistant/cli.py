"""Command-line interface for Zektra Crypto Assistant - DeepSeek."""

import argparse
import sys
from typing import Optional

from zektra_crypto_assistant import CryptoAssistant, DeepSeekConfig


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Zektra AI Crypto Assistant - DeepSeek",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Ask command
    ask_parser = subparsers.add_parser("ask", help="Ask a crypto-related question")
    ask_parser.add_argument("question", help="The question to ask")
    ask_parser.add_argument(
        "--context",
        choices=["crypto_market", "blockchain", "defi", "portfolio", "education"],
        help="Context for the question",
    )

    # Analyze market command
    market_parser = subparsers.add_parser(
        "market",
        help="Analyze cryptocurrency market",
    )
    market_parser.add_argument("symbol", help="Cryptocurrency symbol (e.g., BTC, ETH)")
    market_parser.add_argument(
        "--timeframe",
        default="24h",
        help="Timeframe for analysis (default: 24h)",
    )

    # Explain command
    explain_parser = subparsers.add_parser(
        "explain",
        help="Explain a crypto/blockchain concept",
    )
    explain_parser.add_argument("concept", help="Concept to explain (e.g., DeFi, staking)")

    # Portfolio command
    portfolio_parser = subparsers.add_parser(
        "portfolio",
        help="Analyze a cryptocurrency portfolio",
    )
    portfolio_parser.add_argument(
        "holdings",
        help="Portfolio holdings in format: BTC:0.5,ETH:2.0",
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    try:
        # Initialize assistant
        config = DeepSeekConfig()
        assistant = CryptoAssistant(config=config)

        # Execute command
        if args.command == "ask":
            response = assistant.ask(
                question=args.question,
                context=args.context,
            )
            print(response.answer)

        elif args.command == "market":
            response = assistant.analyze_market(
                symbol=args.symbol,
                timeframe=args.timeframe,
            )
            print(response.answer)

        elif args.command == "explain":
            response = assistant.explain_concept(concept=args.concept)
            print(response.answer)

        elif args.command == "portfolio":
            holdings = _parse_holdings(args.holdings)
            response = assistant.analyze_portfolio(holdings=holdings)
            print(response.answer)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def _parse_holdings(holdings_str: str) -> dict:
    """Parse holdings string into dictionary."""
    holdings = {}
    for item in holdings_str.split(","):
        if ":" in item:
            symbol, amount = item.split(":", 1)
            holdings[symbol.strip().upper()] = float(amount.strip())
    return holdings


if __name__ == "__main__":
    main()


