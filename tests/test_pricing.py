import unittest

from shop.pricing import (
    bulk_price,
    coupon_price,
    format_cents,
    gift_wrap_cents,
    line_total,
    senior_price,
    shipping_cents,
    subtotal,
    tiered_price,
    wholesale_price,
    with_tax,
)


class PricingTests(unittest.TestCase):
    def test_format_cents_shows_dollars_with_two_decimals_and_negative_sign(self):
        self.assertEqual(format_cents(0), "$0.00")
        self.assertEqual(format_cents(1234), "$12.34")
        self.assertEqual(format_cents(5), "$0.05")
        self.assertEqual(format_cents(-150), "-$1.50")

    def test_line_total(self):
        self.assertEqual(line_total(250, 4), 1000)

    def test_negative_quantity_is_refused(self):
        with self.assertRaises(ValueError):
            line_total(100, -1)

    def test_subtotal(self):
        self.assertEqual(subtotal([(250, 2), (125, 4)]), 1000)

    def test_gift_wrap_charges_per_item_with_order_cap_and_refuses_negative_count(self):
        self.assertEqual(gift_wrap_cents(0), 0)
        self.assertEqual(gift_wrap_cents(1), 150)
        self.assertEqual(gift_wrap_cents(6), 900)
        self.assertEqual(gift_wrap_cents(7), 1000)
        self.assertEqual(gift_wrap_cents(10), 1000)
        with self.assertRaises(ValueError):
            gift_wrap_cents(-1)

    def test_bulk_price_discounts_large_lines_and_rounds_half_up(self):
        self.assertEqual(bulk_price(5, 11), 50)
        self.assertEqual(bulk_price(100, 9), 900)

    def test_tiered_price_applies_wholesale_tiers_and_rounds_half_up(self):
        self.assertEqual(tiered_price(100, 50), 4250)
        self.assertEqual(tiered_price(100, 10), 900)
        self.assertEqual(tiered_price(100, 49), 4410)
        self.assertEqual(tiered_price(100, 9), 900)
        self.assertEqual(tiered_price(5, 50), 213)

    def test_wholesale_price_matches_tiered_price_below_200(self):
        self.assertEqual(wholesale_price(100, 199), tiered_price(100, 199))

    def test_wholesale_price_discounts_200_or_more_and_rounds_half_up(self):
        self.assertEqual(wholesale_price(100, 200), 16000)
        self.assertEqual(wholesale_price(1, 201), 161)

    def test_shipping_is_free_at_and_above_threshold(self):
        self.assertEqual(shipping_cents(5000), 0)
        self.assertEqual(shipping_cents(5001), 0)

    def test_shipping_is_flat_rate_below_threshold(self):
        self.assertEqual(shipping_cents(4999), 499)
        self.assertEqual(shipping_cents(4998), 499)

    def test_tax_rounds_half_up(self):
        self.assertEqual(with_tax(1000, 12), 1120)
        self.assertEqual(with_tax(125, 10), 138)

    def test_senior_price_discounts_by_7_5_percent_and_rounds_half_up(self):
        self.assertEqual(senior_price(1000), 925)
        self.assertEqual(senior_price(20), 19)

    def test_coupon_price_applies_supported_codes_and_ignores_other_codes(self):
        self.assertEqual(coupon_price(101, "SAVE15"), 86)
        self.assertEqual(coupon_price(1000, "FIVEOFF"), 500)
        self.assertEqual(coupon_price(400, "FIVEOFF"), 0)
        self.assertEqual(coupon_price(1000, "UNKNOWN"), 1000)

    def test_coupon_price_applies_save25_and_rounds_half_up(self):
        self.assertEqual(coupon_price(1000, "SAVE25"), 750)
        self.assertEqual(coupon_price(101, "SAVE25"), 76)


if __name__ == "__main__":
    unittest.main()
