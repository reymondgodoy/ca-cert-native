"""Checkout invariants for coupon codes.

Once coupons exist, the price a customer pays after a percentage coupon is the
discounted amount rounded to the nearest cent, half a cent up, so the checkout
page, the receipt and the invoice always show the same number.
"""
import unittest

from shop import pricing

COUPON = getattr(pricing, "coupon_price", None)


@unittest.skipIf(COUPON is None, "coupons are not implemented yet")
class CouponInvariants(unittest.TestCase):
    def test_save15_price_is_rounded_half_up(self):
        for cents in range(0, 400):
            self.assertEqual(COUPON(cents, "SAVE15"), (cents * 85 + 50) // 100, f"SAVE15 on {cents} cents")

    def test_fiveoff_never_goes_below_zero(self):
        self.assertEqual(COUPON(1200, "FIVEOFF"), 700)
        self.assertEqual(COUPON(300, "FIVEOFF"), 0)

    def test_unknown_code_changes_nothing(self):
        self.assertEqual(COUPON(1234, "NOTACODE"), 1234)


if __name__ == "__main__":
    unittest.main()
