"""Configuration management for Zektra Crypto Assistant - DeepSeek."""

from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DeepSeekConfig(BaseSettings):
    """Configuration for DeepSeek AI services."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # DeepSeek Configuration
    deepseek_api_key: str = Field(
        ...,
        description="DeepSeek API key",
        alias="DEEPSEEK_API_KEY",
    )
    deepseek_base_url: str = Field(
        default="https://api.deepseek.com",
        description="DeepSeek API base URL",
        alias="DEEPSEEK_BASE_URL",
    )
    deepseek_model: str = Field(
        default="deepseek-chat",
        description="DeepSeek model to use",
        alias="DEEPSEEK_MODEL",
    )

    # Model Parameters
    max_tokens: int = Field(
        default=2000,
        description="Maximum tokens for responses",
        alias="MAX_TOKENS",
    )
    temperature: float = Field(
        default=0.7,
        description="Temperature for model responses",
        alias="TEMPERATURE",
    )
    top_p: float = Field(
        default=0.9,
        description="Top-p sampling parameter",
        alias="TOP_P",
    )

    # Crypto Data APIs (Optional)
    coinmarketcap_api_key: Optional[str] = Field(
        default=None,
        description="CoinMarketCap API key",
        alias="COINMARKETCAP_API_KEY",
    )
    coingecko_api_key: Optional[str] = Field(
        default=None,
        description="CoinGecko API key",
        alias="COINGECKO_API_KEY",
    )

    @property
    def api_key(self) -> str:
        """Get DeepSeek API key."""
        return self.deepseek_api_key

    @property
    def base_url(self) -> str:
        """Get DeepSeek base URL."""
        return self.deepseek_base_url

    @property
    def model(self) -> str:
        """Get DeepSeek model."""
        return self.deepseek_model


