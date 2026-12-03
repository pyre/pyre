#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a foreign key of several fields names them all, with its action
"""


def test():
    """
    Declare a reference of two fields that cascades, and check the declaration of the table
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

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="foreign")
    # build the statement
    statement = tuple(mill.createTable(table=Order))
    # it declares the reference
    assert (
        "  FOREIGN KEY (product, supplier) REFERENCES offers (product, supplier)"
        " ON DELETE CASCADE"
    ) in statement, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
