"""Core scoring helpers. Paper-trading / research only; no live orders."""
from __future__ import annotations

MASTERS = ['Arthur Hayes', 'Evgeny Gaevoy', 'Kanav Kariya', 'Michael Wu', 'Max Boonen', 'Don Wilson', 'Andrei Grachev', 'Jordi Alexander', 'Eugene Ng Ah Sio', 'GCR']
UNIVERSE = ['BTC', 'ETH', 'USDT', 'USDC', 'BNB', 'XRP', 'SOL', 'TRX', 'HYPE', 'STETH']
RULES = ['市值排名前十为观察池', '稳定币与波动币分开处理', '趋势与资金费率结合', '跨交易所套利只做模拟', '极端波动时自动降仓']


def moving_average(values: list[float], window: int) -> float:
    if window <= 0:
        raise ValueError("window must be positive")
    sample = values[-window:]
    return sum(sample) / len(sample)


def momentum(values: list[float], lookback: int = 20) -> float:
    if len(values) <= lookback or values[-lookback - 1] == 0:
        return 0.0
    return values[-1] / values[-lookback - 1] - 1.0


def crypto_score(**kwargs: float) -> float:
    """Return a simple 0-100 research score from named factors.

    Unknown factors are ignored so beginners can add data gradually.
    Positive factors raise the score; risk factors lower it.
    """
    positive = ["roe", "fcf_yield", "moat", "growth", "trend", "carry", "liquidity"]
    negative = ["debt", "peg", "volatility", "drawdown"]
    score = 50.0
    for key in positive:
        score += float(kwargs.get(key, 0.0))
    for key in negative:
        score -= float(kwargs.get(key, 0.0))
    return max(0.0, min(100.0, score))


def position_size(capital: float, risk_pct: float, stop_distance_pct: float) -> float:
    """Risk-based position size. Example: risk 1% with a 5% stop."""
    if capital <= 0 or risk_pct <= 0 or stop_distance_pct <= 0:
        return 0.0
    return capital * risk_pct / stop_distance_pct
