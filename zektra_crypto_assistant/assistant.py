"""Main Crypto Assistant implementation using DeepSeek AI."""

from typing import Optional, Dict, Any, List
from openai import OpenAI
from pydantic import BaseModel

from zektra_crypto_assistant.config import DeepSeekConfig


class AssistantResponse(BaseModel):
    """Response from the crypto assistant."""

    answer: str
    context: Optional[Dict[str, Any]] = None
    sources: Optional[List[str]] = None
    confidence: Optional[float] = None
    model_used: Optional[str] = None


class CryptoAssistant:
    """AI-powered crypto assistant using DeepSeek AI services."""

    def __init__(self, config: Optional[DeepSeekConfig] = None):
        """
        Initialize the crypto assistant.

        Args:
            config: DeepSeek configuration. If None, loads from environment.
        """
        self.config = config or DeepSeekConfig()
        self.client = OpenAI(
            api_key=self.config.deepseek_api_key,
            base_url=self.config.deepseek_base_url,
        )

    def ask(
        self,
        question: str,
        context: Optional[str] = None,
    ) -> AssistantResponse:
        """
        Ask a crypto-related question to the assistant.

        Args:
            question: The question to ask
            context: Optional context (e.g., "crypto_market", "blockchain", "defi")

        Returns:
            AssistantResponse with answer and metadata
        """
        system_prompt = self._build_system_prompt(context)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ]

        response = self.client.chat.completions.create(
            model=self.config.deepseek_model,
            messages=messages,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            top_p=self.config.top_p,
        )

        answer = response.choices[0].message.content or ""

        return AssistantResponse(
            answer=answer,
            context={"model": self.config.deepseek_model},
            model_used=self.config.deepseek_model,
        )

    def analyze_market(
        self,
        symbol: str,
        timeframe: str = "24h",
    ) -> AssistantResponse:
        """
        Analyze cryptocurrency market data.

        Args:
            symbol: Cryptocurrency symbol (e.g., "BTC", "ETH")
            timeframe: Timeframe for analysis (e.g., "24h", "7d", "30d")

        Returns:
            AssistantResponse with market analysis
        """
        question = f"Provide a detailed market analysis for {symbol} over the {timeframe} timeframe. Include price trends, volume analysis, and key indicators."
        return self.ask(question, context="crypto_market")

    def analyze_portfolio(
        self,
        holdings: Dict[str, float],
    ) -> AssistantResponse:
        """
        Analyze a cryptocurrency portfolio.

        Args:
            holdings: Dictionary of symbol -> amount (e.g., {"BTC": 0.5, "ETH": 2.0})

        Returns:
            AssistantResponse with portfolio analysis
        """
        holdings_str = ", ".join([f"{amount} {symbol}" for symbol, amount in holdings.items()])
        question = f"Analyze this cryptocurrency portfolio: {holdings_str}. Provide risk assessment, diversification analysis, and recommendations."
        return self.ask(question, context="portfolio")

    def explain_concept(
        self,
        concept: str,
    ) -> AssistantResponse:
        """
        Explain a cryptocurrency or blockchain concept.

        Args:
            concept: The concept to explain (e.g., "DeFi", "staking", "NFT")

        Returns:
            AssistantResponse with explanation
        """
        question = f"Explain {concept} in the context of cryptocurrency and blockchain technology. Make it clear and accessible."
        return self.ask(question, context="education")

    def _build_system_prompt(self, context: Optional[str] = None) -> str:
        """Build the system prompt based on context."""
        base_prompt = """You are an expert cryptocurrency and blockchain assistant powered by DeepSeek AI. 
You provide accurate, insightful, and helpful information about cryptocurrencies, blockchain technology, 
DeFi, NFTs, and related topics. Always prioritize accuracy and provide balanced perspectives."""

        context_prompts = {
            "crypto_market": "Focus on market analysis, price trends, trading insights, and market dynamics.",
            "blockchain": "Focus on blockchain technology, consensus mechanisms, and technical details.",
            "defi": "Focus on decentralized finance protocols, yield farming, and DeFi strategies.",
            "portfolio": "Focus on portfolio management, risk assessment, and investment strategies.",
            "education": "Focus on clear explanations suitable for both beginners and advanced users.",
        }

        if context and context in context_prompts:
            base_prompt += f"\n\n{context_prompts[context]}"

        return base_prompt


