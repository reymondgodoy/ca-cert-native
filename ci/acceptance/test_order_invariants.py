"""Order-level invariants every pricing change must keep.

Once bulk pricing exists, an order's subtotal must charge each line exactly
what `bulk_price` charges for it, so the cart and the invoice always agree.
"""
import unittest

from shop import pricing

BULK = getattr(pricing, "bulk_price", None)


@unittest.skipIf(BULK is None, "bulk pricing is not implemented yet")
class OrderInvariants(unittest.TestCase):
    def test_subtotal_charges_each_line_its_bulk_price(self):
        lines = [(1111, 11), (250, 3)]
        self.assertEqual(pricing.subtotal(lines), sum(BULK(unit, qty) for unit, qty in lines))


if __name__ == "__main__":
    unittest.main()
