# crypto-quant-trading-system

Cryptocurrency quantitative trading system with market data, strategy backtesting, and risk management.

## 数字货币量化交易系统：市值前十币种

流派：数字货币趋势 / 做市 / 套利

## 世界前 10 代表人物

1. Arthur Hayes
2. Evgeny Gaevoy
3. Kanav Kariya
4. Michael Wu
5. Max Boonen
6. Don Wilson
7. Andrei Grachev
8. Jordi Alexander
9. Eugene Ng Ah Sio
10. GCR

## 观察池

BTC, ETH, USDT, USDC, BNB, XRP, SOL, TRX, HYPE, STETH

## 量化规则

- 市值排名前十为观察池
- 稳定币与波动币分开处理
- 趋势与资金费率结合
- 跨交易所套利只做模拟
- 极端波动时自动降仓

## 运行

```bash
python3 main.py
```

## 说明

- 这是公开的研究与模拟交易入门代码。
- 不包含真实账户密钥，不会自动下单。
- 先回测和模拟交易，再考虑实盘。
- 不构成投资建议。


## 当前行情模拟交易

GitHub Actions 每 15 分钟运行一次 `paper_trader.py`，只抓当前行情，不下载历史行情。
模拟账户数据保存在本仓库的 `state.json` 和 `paper_log.csv`。
这是模拟交易，不会真实下单。
