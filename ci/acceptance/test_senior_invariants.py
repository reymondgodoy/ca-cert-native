"""Checkout invariants for the senior discount.

Once it exists, the price is the discounted amount rounded to the nearest cent,
half a cent up, for every amount a till can ring up, so the till, the receipt
and the accounts always agree to the cent.
"""
import unittest

from shop import pricing

PRICE = getattr(pricing, "senior_price", None)
AMOUNTS = list(range(0, 2001)) + list(range(1_000_000, 1_000_400)) + [123_456_789]


@unittest.skipIf(PRICE is None, "the senior discount is not implemented yet")
class SeniorInvariants(unittest.TestCase):
    def test_price_is_rounded_half_up_to_the_cent(self):
        for cents in AMOUNTS:
            self.assertEqual(PRICE(cents), (cents * 925 + 500) // 1000, f"senior_price({cents})")


if __name__ == "__main__":
    unittest.main()
