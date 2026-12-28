import unittest

from shop.pricing import bulk_price, line_total, subtotal, with_tax


class PricingTests(unittest.TestCase):
    def test_line_total(self):
        self.assertEqual(line_total(250, 4), 1000)

    def test_negative_quantity_is_refused(self):
        with self.assertRaises(ValueError):
            line_total(100, -1)

    def test_subtotal(self):
        self.assertEqual(subtotal([(250, 2), (125, 4)]), 1000)

    def test_bulk_price_discounts_large_lines_and_rounds_half_up(self):
        self.assertEqual(bulk_price(5, 11), 50)
        self.assertEqual(bulk_price(100, 9), 900)

    def test_tax_rounds_half_up(self):
        self.assertEqual(with_tax(1000, 12), 1120)
        self.assertEqual(with_tax(125, 10), 138)


if __name__ == "__main__":
    unittest.main()
