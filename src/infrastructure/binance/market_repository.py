from datetime import datetime
from src.domain.entities.market import Price, OHLCV

class BinanceMarketRepository:
    def __init__(self, client) -> None:
        self._client = client

    def get_price(self, symbol: str) -> Price:
        ticker = self._client.get_symbol_ticker(symbol=symbol)
        return Price(
            symbol=ticker["symbol"],
            value=float(ticker["price"]),
            timestamp=datetime.now(),
        )

    def get_ohlcv(self, symbol: str, interval: str, limit: int) -> list[OHLCV]:
        klines = self._client.get_klines(symbol=symbol, interval=interval, limit=limit)
        return [
            OHLCV(
                symbol=symbol,
                timestamp=datetime.fromtimestamp(k[0] / 1000),
                open=float(k[1]),
                high=float(k[2]),
                low=float(k[3]),
                close=float(k[4]),
                volume=float(k[5]),
            )
            for k in klines
        ]