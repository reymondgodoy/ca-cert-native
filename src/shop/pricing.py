"""Order pricing: line totals, discounts and tax, in integer cents."""


def format_cents(cents: int) -> str:
    """Format an integer cent amount as a dollar string."""
    amount = abs(cents)
    formatted = f"${amount // 100}.{amount % 100:02d}"
    return f"-{formatted}" if cents < 0 else formatted


def line_total(unit_cents: int, quantity: int) -> int:
    """The price of one order line."""
    if quantity < 0:
        raise ValueError("quantity must not be negative")
    return unit_cents * quantity


def bulk_price(unit_cents: int, quantity: int) -> int:
    """The line price with a 10% discount for 10 or more items."""
    total = line_total(unit_cents, quantity)
    if quantity < 10:
        return total
    return (total * 90 + 50) // 100


def tiered_price(unit_cents: int, quantity: int) -> int:
    """The line price with tiered discounts for wholesale quantities."""
    total = line_total(unit_cents, quantity)
    if quantity < 10:
        return total
    if quantity < 50:
        return (total * 90 + 50) // 100
    return (total * 85 + 50) // 100


def wholesale_price(unit_cents: int, quantity: int) -> int:
    """The line price with a 20% discount for 200 or more items."""
    total = line_total(unit_cents, quantity)
    if quantity < 200:
        return tiered_price(unit_cents, quantity)
    return (total * 80 + 50) // 100


def subtotal(lines: list[tuple[int, int]]) -> int:
    """The sum of every (unit_cents, quantity) line."""
    return sum(wholesale_price(unit, quantity) for unit, quantity in lines)


def shipping_cents(subtotal_cents: int) -> int:
    """The shipping price for an order subtotal in cents."""
    if subtotal_cents >= 5000:
        return 0
    return 499


def gift_wrap_cents(item_count: int) -> int:
    """The gift-wrapping price for the number of wrapped items."""
    if item_count < 0:
        raise ValueError("item_count must not be negative")
    return min(item_count * 150, 1000)


def with_tax(cents: int, rate_percent: int) -> int:
    """`cents` plus tax at `rate_percent`, rounded half up to the cent."""
    return cents + (cents * rate_percent + 50) // 100


def senior_price(subtotal_cents: int) -> int:
    """The order price for a senior, with a 7.5% discount."""
    return (subtotal_cents * 925 + 500) // 1000


def coupon_price(subtotal_cents: int, code: str) -> int:
    """The order price after applying a coupon code."""
    code = code.strip().upper()
    if code == "SAVE15":
        return (subtotal_cents * 85 + 50) // 100
    if code == "SAVE25":
        return (subtotal_cents * 75 + 50) // 100
    if code == "FIVEOFF":
        return max(0, subtotal_cents - 500)
    return subtotal_cents

