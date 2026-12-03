#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a reference converts its values into the type of the field it refers to
"""


def test():
    """
    Build a price from the text of the key of its product, and check the value it holds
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

    # a price whose product is given as text, as a file holds it
    price = Price.pyre_immutable(product="1001")
    # holds the key of the product as an integer
    assert price.product == 1001 and type(price.product) is int, price.product
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
