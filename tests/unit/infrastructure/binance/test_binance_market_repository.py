from datetime import datetime
from unittest.mock import MagicMock
from src.domain.entities.market import Price, OHLCV
from src.infrastructure.binance.market_repository import BinanceMarketRepository

def test_get_price_returns_price_entity():
    mock_client = MagicMock()
    mock_client.get_symbol_ticker.return_value = {"symbol": "BTCUSDT", "price": "95000.0"}

    repo = BinanceMarketRepository(client=mock_client)
    price = repo.get_price("BTCUSDT")

    assert isinstance(price, Price)
    assert price.symbol == "BTCUSDT"
    assert price.value == 95000.0

def test_get_ohlcv_returns_list_of_ohlcv_entities():
    mock_client = MagicMock()
    mock_client.get_klines.return_value = [
        [1704067200000, "94000.0", "96000.0", "93000.0", "95000.0",
         "142.5",
         1704067500000, "0", 100, "0", "0", "0"],
    ]
    repo = BinanceMarketRepository(client=mock_client)
    candles = repo.get_ohlcv("BTCUSDT", interval="15m", limit=1)

    assert len(candles) == 1
    assert isinstance(candles[0], OHLCV)
    assert candles[0].close == 95000.0