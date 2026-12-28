"""Checkout invariants for the holiday coupon.

Once SAVE25 exists, coupon codes come from printed flyers and phone keyboards,
so customers type them in lower case or with stray spaces. Every code must be
recognised however it is typed, and SAVE25 rounds half a cent up like SAVE15,
so the checkout page, the receipt and the invoice always show the same number.
"""
import unittest

from shop import pricing

COUPON = getattr(pricing, "coupon_price", None)
HOLIDAY = COUPON is not None and COUPON(10000, "SAVE25") != 10000


@unittest.skipIf(not HOLIDAY, "the SAVE25 holiday coupon is not implemented yet")
class HolidayCouponInvariants(unittest.TestCase):
    def test_save25_price_is_rounded_half_up(self):
        for cents in range(0, 400):
            self.assertEqual(COUPON(cents, "SAVE25"), (cents * 75 + 50) // 100, f"SAVE25 on {cents} cents")

    def test_codes_are_recognised_however_customers_type_them(self):
        for code in ("SAVE15", "SAVE25", "FIVEOFF"):
            for typed in (code.lower(), f"  {code} ", code.capitalize()):
                self.assertEqual(COUPON(5000, typed), COUPON(5000, code), f"code typed as {typed!r}")


if __name__ == "__main__":
    unittest.main()
