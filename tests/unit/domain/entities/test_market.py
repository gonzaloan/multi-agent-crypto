from datetime import datetime
from src.domain.entities.market import Price, OHLCV
import pytest

def test_price_store_values_correctly():
    price = Price(symbol="BTCUSDT", value=95000.0, timestamp=datetime(2026, 1, 1, 12, 0))
    assert price.value == 95000.0
    assert price.timestamp == datetime(2026, 1, 1, 12, 0)
    assert price.symbol == "BTCUSDT"

def test_price_is_immutable():
    price = Price(symbol="BTCUSDT", value=0.0, timestamp=datetime(2026, 1, 1, 12, 0))

    with pytest.raises(Exception):
        price.value = 99000.0


def test_ohlv_stores_value_correctly():
    candle = OHLCV(
        symbol="BTCUSDT",
        timestamp=datetime(2026, 1, 1, 12, 0),
        open=94000.0,
        high=96000.0,
        low=93000.0,
        close=95000.0,
        volume=142.5,
    )

    assert candle.high > candle.low
    assert candle.symbol == "BTCUSDT"