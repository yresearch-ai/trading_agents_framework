[![Join our Discord](https://img.shields.io/badge/Join%20our%20Discord-5865F2?logo=discord&logoColor=white&style=for-the-badge)](https://discord.gg/FHYTQeh4)
# Trading Agents Framework — Lightweight Trading & Backtesting

Trading Agents Framework (TAF) is a modular Python framework for backtesting and running trading strategies, including AI-driven agents. It helps you assemble a clean pipeline — data → indicators/features → agent → simulation/live → metrics — with minimal boilerplate and strong extensibility.

## Why TAF

🤖 **AI Agents**: Use LLMs (e.g., OpenAI) or plug in your own policy to make trading decisions.

📈 **Indicators**: Built-ins (SMA/RSI) plus an easy path to add custom features.

🕒 **Data**: Historical by default; live market streams via exchange APIs (planned).

💼 **Portfolio & Risk**: Position tracking, P&L, position sizing, risk limits.

🧩 **Modular**: Swap data providers, indicators, agents, and simulation engines.

## Installation

### Prerequisites

- Python 3.9+
- (Optional) OpenAI API key for LLM agents

### Setup

```bash
# Clone the repository
git clone <repository-url>
cd trading-agents-framework

# Create and activate virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install the package in development mode
pip install -e .
```

## Quick Start

Use `SimpleSimulation` for a minimal backtest:

```python
from datetime import datetime
from src.simulation.simple import SimpleSimulation

sim = SimpleSimulation(
    symbol="BTC-USD",
    initial_balance=1000.0,
    trade_size_percent=0.2,  # risk up to 20% per trade
    start_date=datetime.strptime("2025-01-01", "%Y-%m-%d"),
    end_date=datetime.strptime("2025-01-05", "%Y-%m-%d"),
    openai_model="gpt-4",
    openai_api_key="sk-your-key-here",
    strategy_prompt="Make as much money as possible",
)

sim.start(step_size=24)  # 24h decision interval
```

### Key Knobs

- **`symbol`** — the instrument to trade
- **`initial_balance`** — starting capital
- **`trade_size_percent`** — per-trade risk (e.g., 0.1 = 10%)
- **`strategy_prompt`** — guiding rules/objectives for the AI agent
- **`step_size`** — decision cadence (24=daily, 1=hourly, etc.)

### Built-in Indicators (default)

- SMA30, SMA50
- RSI7

Add your own under `src/market/indicators/`.

### Supported Symbols (current)

```
BTC-USD, ETH-USD, ADA-USD, DOT-USD, LINK-USD,
LTC-USD, BCH-USD, XRP-USD, BNB-USD, SOL-USD
```


## Current Limitations

- **Data provider**: YFinance only
- **Indicators**: SMA (30,50) and RSI (7)
- **Instruments**: the 10 crypto pairs listed above
- **Agents**: GPT-compatible (OpenAI) as the primary option

## Development Plan (Roadmap)

### 1) Data Sources: News + Sentiment + On-Chain

**News/Sentiment**: connectors for CryptoPanic / NewsAPI / X(Twitter) / Reddit.
- Pipeline: normalization → dedup → language detection → tokenization → sentiment → entity linking (tickers/coins).

**On-chain**: integrate Glassnode / Dune / Etherscan / The Graph.
- Metrics: active addresses, exchange inflows/outflows, whale transfers, funding rates (if available).

**Feature Store**: unified, time-aligned features (OHLCV, technicals, sentiment, on-chain) with clear schemas and resampling.

**Data QA**: missing-data handling, spike filters, outlier controls, reproducible transformations.

### 2) Exchange APIs for Real-Time Trading

**CCXT adapters**: Binance, Bybit, OKX, Coinbase (spot/derivatives where possible).

**Market streams**: WebSocket feeds (trades, ticker, L2 order book).

**Execution layer**: order manager (Market/Limit/IOC/FOK), retry & idempotency, slippage model, exchange constraints (lot size, price step).

**Secrets & Safety**: .env/vault for keys, restricted account permissions (no withdrawals), per-exchange sandboxes when available.

**Paper Trading**: live market data with simulated fills (no real orders).

### 3) Real-Time Trading Agent

**Event Loop**: react to ticks/candles/news/on-chain events; configurable triggers.

**State & Memory**: maintain positions, exposure, recent signals, market regime.

**Policy**: entry/exit rules combining indicators + sentiment + on-chain features; human-readable rationales for each decision.

**Risk**: position sizing (volatility/Kelly-like), stop-loss/take-profit, max drawdown & daily loss limits.

**Latency Budget**: measure end-to-end delay (ingest → decide → route → exchange ack).

**Live Metrics**: real-time PnL, win-rate, Sharpe, exposure, and per-symbol heat maps.

### 4) Better Backtesting & Validation

**Walk-forward / rolling validation** and nested CV for robustness.

**Costs & Frictions**: commissions, spread, slippage, funding/financing.

**Regime detection**: bull/bear/sideways regimes with policy switches.

**Experiment Tracking**: MLflow / Weights & Biases / Langfuse for strategy and prompt versioning.

### 5) Indicators & Instruments Expansion

**Indicators**: MACD, Bollinger Bands, Stochastic, ATR, Ichimoku, custom feature transforms.

**Instruments**: more crypto pairs, equities, forex, commodities.

### 6) Advanced Features

**Portfolio optimization**: risk parity, Black–Litterman, CVaR.

**Multi-agent ensembles**: rule-based + LLM + RL hybrids.

**Backtest↔Live parity**: consistent rounding, lot/price steps, order constraints.

**Safeguards**: kill-switch, max daily loss, circuit breakers, trading windows.

## Project Structure

```
src/
├── agent/           # Trading agents and strategies
├── market/          # Data providers and technical indicators
├── simulation/      # Backtesting simulation engines
├── trading/         # Portfolio and trade management
└── utils/           # Configuration and utilities
```

## Community & Collaboration

**TL;DR**: We ❤️ contributions. Open an issue, start a discussion, or send a PR.

This framework is designed to be easily extensible:
- Add new data providers in `src/market/data/providers/`
- Implement custom indicators in `src/market/indicators/`
- Create new agent types in `src/agent/`
- Develop additional simulation engines in `src/simulation/`

## License

[Add your license information here]

## Support

For questions, issues, or contributions, please create an issue or contact the maintainers.
