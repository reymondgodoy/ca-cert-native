"""Order invariants for tiered bulk pricing.

Once a second bulk tier exists, an order's subtotal must charge every line
exactly what `tiered_price` charges for it, so the cart and the invoice agree
for large wholesale orders too.
"""
import unittest

from shop import pricing

TIERED = getattr(pricing, "tiered_price", None)


@unittest.skipIf(TIERED is None, "tiered bulk pricing is not implemented yet")
class TierInvariants(unittest.TestCase):
    def test_subtotal_charges_each_line_its_tiered_price(self):
        lines = [(1999, 60), (1111, 11), (250, 3)]
        self.assertEqual(pricing.subtotal(lines), sum(TIERED(unit, qty) for unit, qty in lines))


if __name__ == "__main__":
    unittest.main()
