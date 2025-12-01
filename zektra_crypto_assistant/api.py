"""FastAPI application for Zektra Crypto Assistant - DeepSeek."""

from typing import Optional, Dict
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from zektra_crypto_assistant import CryptoAssistant, DeepSeekConfig

# Initialize FastAPI app
app = FastAPI(
    title="Zektra AI Crypto Assistant - DeepSeek",
    description="AI-powered crypto assistant API built on DeepSeek AI",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize assistant (singleton)
assistant: Optional[CryptoAssistant] = None


def get_assistant() -> CryptoAssistant:
    """Get or create the crypto assistant instance."""
    global assistant
    if assistant is None:
        config = DeepSeekConfig()
        assistant = CryptoAssistant(config=config)
    return assistant


# Request/Response Models
class AskRequest(BaseModel):
    """Request model for asking questions."""

    question: str = Field(..., description="The question to ask")
    context: Optional[str] = Field(
        None,
        description="Context for the question",
        examples=["crypto_market", "blockchain", "defi", "portfolio", "education"],
    )


class MarketAnalysisRequest(BaseModel):
    """Request model for market analysis."""

    symbol: str = Field(..., description="Cryptocurrency symbol (e.g., BTC, ETH)")
    timeframe: str = Field(
        default="24h",
        description="Timeframe for analysis",
        examples=["24h", "7d", "30d"],
    )


class PortfolioAnalysisRequest(BaseModel):
    """Request model for portfolio analysis."""

    holdings: Dict[str, float] = Field(
        ...,
        description="Portfolio holdings as symbol -> amount",
        examples=[{"BTC": 0.5, "ETH": 2.0, "SOL": 10.0}],
    )


class ExplainRequest(BaseModel):
    """Request model for explaining concepts."""

    concept: str = Field(..., description="Concept to explain (e.g., DeFi, staking)")


class AssistantResponse(BaseModel):
    """Response model from the assistant."""

    answer: str
    context: Optional[Dict] = None
    sources: Optional[list] = None
    confidence: Optional[float] = None
    model_used: Optional[str] = None


# API Endpoints
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "Zektra AI Crypto Assistant - DeepSeek",
        "version": "0.1.0",
        "status": "running",
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/ask", response_model=AssistantResponse)
async def ask_question(request: AskRequest):
    """
    Ask a crypto-related question to the assistant.

    Args:
        request: AskRequest with question and optional parameters

    Returns:
        AssistantResponse with answer and metadata
    """
    try:
        assistant = get_assistant()
        response = assistant.ask(
            question=request.question,
            context=request.context,
        )
        return AssistantResponse(
            answer=response.answer,
            context=response.context,
            sources=response.sources,
            confidence=response.confidence,
            model_used=response.model_used,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/market/analyze", response_model=AssistantResponse)
async def analyze_market(request: MarketAnalysisRequest):
    """
    Analyze cryptocurrency market data.

    Args:
        request: MarketAnalysisRequest with symbol and timeframe

    Returns:
        AssistantResponse with market analysis
    """
    try:
        assistant = get_assistant()
        response = assistant.analyze_market(
            symbol=request.symbol,
            timeframe=request.timeframe,
        )
        return AssistantResponse(
            answer=response.answer,
            context=response.context,
            sources=response.sources,
            confidence=response.confidence,
            model_used=response.model_used,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/portfolio/analyze", response_model=AssistantResponse)
async def analyze_portfolio(request: PortfolioAnalysisRequest):
    """
    Analyze a cryptocurrency portfolio.

    Args:
        request: PortfolioAnalysisRequest with holdings

    Returns:
        AssistantResponse with portfolio analysis
    """
    try:
        assistant = get_assistant()
        response = assistant.analyze_portfolio(
            holdings=request.holdings,
        )
        return AssistantResponse(
            answer=response.answer,
            context=response.context,
            sources=response.sources,
            confidence=response.confidence,
            model_used=response.model_used,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/explain", response_model=AssistantResponse)
async def explain_concept(request: ExplainRequest):
    """
    Explain a cryptocurrency or blockchain concept.

    Args:
        request: ExplainRequest with concept to explain

    Returns:
        AssistantResponse with explanation
    """
    try:
        assistant = get_assistant()
        response = assistant.explain_concept(
            concept=request.concept,
        )
        return AssistantResponse(
            answer=response.answer,
            context=response.context,
            sources=response.sources,
            confidence=response.confidence,
            model_used=response.model_used,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/models")
async def list_models():
    """
    List available DeepSeek models.

    Returns:
        List of available model IDs
    """
    return {
        "models": {
            "deepseek-chat": "General purpose conversational AI",
            "deepseek-coder": "Code-focused AI model",
        },
        "default": "deepseek-chat",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)


