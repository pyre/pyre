#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres removes the rows that refer by several fields to a deleted row when
their reference cascades
"""


def test():
    """
    Withdraw an offer, and check its orders go with it
    """
    # access the package
    import pyre.db

    # a table of offers
    class Offer(pyre.db.table, id="pyre_foreign_offers"):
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
    class Order(pyre.db.table, id="pyre_foreign_orders"):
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

    # connect
    db = pyre.db.postgres(name="foreign").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table of offers
        db.createTable(Offer)
        # and the one of orders
        db.createTable(Order)
        # write two offers of a product
        db.insert(
            Offer.pyre_immutable(product="widget", supplier="acme", price=3),
            Offer.pyre_immutable(product="widget", supplier="brix", price=4),
        )
        # and an order of each
        db.insert(
            Order.pyre_immutable(id=1, product="widget", supplier="acme", quantity=10),
            Order.pyre_immutable(id=2, product="widget", supplier="brix", quantity=20),
        )
        # withdraw the first offer
        db.delete(Offer, (Offer.product == "widget") & (Offer.supplier == "acme"))
        # the order of the other one is all that is left
        assert [row.id for row in db.select(Order)] == [2]
    # either way
    finally:
        # leave nothing behind
        db.execute("ROLLBACK")
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
