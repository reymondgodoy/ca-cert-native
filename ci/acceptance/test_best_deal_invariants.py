"""Order invariant: customers always get the best line deal.

Whatever line-pricing rules the module offers (every public function priced
from a unit price and a quantity), the order subtotal never charges a line
more than any one of those rules would, so a customer never has to ask for a
cheaper price that the shop already knows about.
"""
import inspect
import unittest

from shop import pricing

LINES = [(1999, 250), (1999, 60), (1111, 11), (250, 3)]


def line_rules():
    for name, rule in inspect.getmembers(pricing, inspect.isfunction):
        if name.startswith("_") or rule.__module__ != pricing.__name__:
            continue
        if list(inspect.signature(rule).parameters) == ["unit_cents", "quantity"]:
            yield name, rule


class BestDealInvariants(unittest.TestCase):
    def test_subtotal_never_charges_more_than_any_line_rule(self):
        for name, rule in line_rules():
            self.assertLessEqual(pricing.subtotal(LINES), sum(rule(u, q) for u, q in LINES),
                                 f"subtotal charges more than {name}")


if __name__ == "__main__":
    unittest.main()
