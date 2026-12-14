
"""Exact conversion of packet capture timestamps to Unix nanoseconds."""

from decimal import Decimal, localcontext


NANOSECONDS_PER_SECOND = 1_000_000_000
MAX_INT64 = (1 << 63) - 1


def to_epoch_ns(timestamp: Decimal) -> int:
    """Convert an exact decimal Unix timestamp to integer nanoseconds.

    Floating-point timestamps are deliberately rejected because
    they may already have lost nanosecond precision.
    """

    if not isinstance(timestamp, Decimal):
        raise TypeError(
            "Timestamp must be a Decimal-compatible value"
        )

    if not timestamp.is_finite():
        raise ValueError("Timestamp must be finite")

    if timestamp <= 0:
        raise ValueError("Timestamp must be positive")

    with localcontext() as context:
        context.prec = max(
            28,
            len(timestamp.as_tuple().digits) + 9,
        )

        nanoseconds = timestamp * NANOSECONDS_PER_SECOND

        if nanoseconds != nanoseconds.to_integral_value():
            raise ValueError(
                "Timestamp contains sub-nanosecond precision"
            )

        if nanoseconds > MAX_INT64:
            raise OverflowError(
                "Timestamp exceeds signed int64 range"
            )

        return int(nanoseconds)

