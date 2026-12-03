#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres hands back a fixed point number at the scale of its column, and rounds one
with more digits than the column keeps a half away from zero
"""


def test():
    """
    Write prices with trailing zeros and with a digit past the cent, and check how they read back
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="pyre_decimal_scale"):
        """
        Items and their prices
        """

        # the key
        sku = pyre.db.int().primary()
        # and the price, to the cent
        price = pyre.db.decimal(precision=7, scale=2)

    # the prices, in the order of the keys
    class Prices(pyre.db.query, item=Item):
        """
        The price of each item
        """

        # the key
        sku = item.sku
        # the price
        price = item.price
        # in the order of the keys
        order = (sku,)

    # connect
    db = pyre.db.postgres(name="decimals").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Item)
        # with prices that end in zeros, and prices halfway between cents and below the half
        db.insert(
            Item.pyre_immutable(sku=1, price="2.10"),
            Item.pyre_immutable(sku=2, price="120.00"),
            Item.pyre_immutable(sku=3, price="2.105"),
            Item.pyre_immutable(sku=4, price="-2.105"),
            Item.pyre_immutable(sku=5, price="2.104"),
        )
        # read them back, by their text, since a number with fewer digits is equal to them
        prices = [str(row.price) for row in db.select(Prices)]
        # they have the digits of the column, and the halves round away from zero
        assert prices == ["2.10", "120.00", "2.11", "-2.11", "2.10"], prices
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
