"""Setup script for zektra-ai-crypto-assistant-deepseek."""

from setuptools import setup

# Read the README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="zektra-ai-crypto-assistant-deepseek",
    version="0.1.0",
    author="Zektra Team",
    author_email="dev@zektra.xyz",
    description="AI-powered crypto assistant built on DeepSeek AI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/zektraxyz/zektra-ai-crypto-assistant-deepseek",
    packages=["zektra_crypto_assistant"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=[
        "openai>=1.12.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.5.0",
        "pydantic-settings>=2.1.0",
        "requests>=2.31.0",
        "typing-extensions>=4.8.0",
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.1.0",
            "black>=23.11.0",
            "ruff>=0.1.6",
            "mypy>=1.7.0",
            "ipython>=8.17.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "zektra-crypto-assistant=zektra_crypto_assistant.cli:main",
        ],
    },
)


