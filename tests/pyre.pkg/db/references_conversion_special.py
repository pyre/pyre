#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a reference leaves alone the special values and the slots of prepared statements
"""


def test():
    """
    Build prices whose product is NULL, DEFAULT and a slot, and check the values they hold
    """
    # access the package
    import pyre.db

    # a table of products, whose keys are integers
    class Product(pyre.db.table, id="products"):
        """
        Products
        """

        # the key
        sku = pyre.db.int().primary()

    # and their prices
    class Price(pyre.db.table, id="prices"):
        """
        Prices
        """

        # the product
        product = pyre.db.reference(key=Product.sku)

    # a price whose product is {NULL}
    assert Price.pyre_immutable(product=pyre.db.null).product is pyre.db.null
    # one whose product is the default
    assert Price.pyre_immutable(product=pyre.db.default).product is pyre.db.default
    # a slot of a prepared statement
    slot = pyre.db.parameter(name="product")
    # stands for the product of a price until the statement runs
    assert Price.pyre_immutable(product=slot).product is slot
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
