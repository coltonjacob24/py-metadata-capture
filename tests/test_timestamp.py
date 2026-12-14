
from decimal import Decimal

import pytest
from scapy.utils import EDecimal

from collector.timestamp import MAX_INT64, to_epoch_ns


@pytest.mark.parametrize(
    ("timestamp", "expected"),
    [
        (
            "1797208498.307114032",
            1797208498307114032,
        ),
        (
            "1797208546.432229820",
            1797208546432229820,
        ),
        (
            "1797208604.618559773",
            1797208604618559773,
        ),
        (
            "1797208898.864516053",
            1797208898864516053,
        ),
        (
            "1797208945.807813995",
            1797208945807813995,
        ),
        (
            "1797208988.543225773",
            1797208988543225773,
        ),
        (
            "1797000000.000000001",
            1797000000000000001,
        ),
        (
            "1797000000.999999999",
            1797000000999999999,
        ),
        (
            "1797000000.123456",
            1797000000123456000,
        ),
        (
            "1797000000",
            1797000000000000000,
        ),
    ],
)
def test_exact_timestamp_conversion(timestamp, expected):
    result = to_epoch_ns(EDecimal(timestamp))

    assert result == expected
    assert isinstance(result, int)
    assert len(str(result)) == 19


def test_standard_decimal():
    assert to_epoch_ns(
        Decimal("1797000000.000000001")
    ) == 1797000000000000001


def test_adjacent_nanoseconds_remain_distinct():
    first = to_epoch_ns(
        EDecimal("1797000000.000000001")
    )

    second = to_epoch_ns(
        EDecimal("1797000000.000000002")
    )

    assert second - first == 1


def test_maximum_int64_timestamp():
    assert to_epoch_ns(
        Decimal("9223372036.854775807")
    ) == MAX_INT64


def test_int64_overflow():
    with pytest.raises(OverflowError):
        to_epoch_ns(
            Decimal("9223372036.854775808")
        )


@pytest.mark.parametrize(
    "timestamp",
    [
        Decimal("0"),
        Decimal("-1"),
        Decimal("NaN"),
        Decimal("Infinity"),
        Decimal("-Infinity"),
        Decimal("1797000000.0000000001"),
    ],
)
def test_invalid_decimal_timestamp(timestamp):
    with pytest.raises(ValueError):
        to_epoch_ns(timestamp)


@pytest.mark.parametrize(
    "timestamp",
    [
        1797000000.123456789,
        "1797000000.123456789",
        1797000000,
        None,
    ],
)
def test_invalid_timestamp_type(timestamp):
    with pytest.raises(TypeError):
        to_epoch_ns(timestamp)

