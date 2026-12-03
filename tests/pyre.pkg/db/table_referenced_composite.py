#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table refers to the table of a foreign key of several fields
"""


def test():
    """
    Declare a reference of two fields, and ask for the tables the table refers to
    """
    # access the package
    import pyre.db

    # a table of offers
    class Offer(pyre.db.table, id="offers"):
        # the product
        product = pyre.db.str()
        # the supplier
        supplier = pyre.db.str()
        # and the price
        price = pyre.db.int()

    # whose key is the product
    Offer.pyre_primaryKey(Offer.product)
    # and the supplier
    Offer.pyre_primaryKey(Offer.supplier)

    # a table of orders
    class Order(pyre.db.table, id="orders"):
        # the key
        id = pyre.db.int().primary()
        # the product
        product = pyre.db.str()
        # the supplier
        supplier = pyre.db.str()
        # and the quantity
        quantity = pyre.db.int()

    # each of which refers to an offer, and goes away with it
    Order.pyre_foreignKey(
        field=(Order.product, Order.supplier),
        foreign=(Offer.product, Offer.supplier),
        onDelete=pyre.db.cascade,
    )

    # the orders refer to the offers
    assert Order.pyre_referencedTables() == (Offer,), Order.pyre_referencedTables()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
