#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite reads a fixed point number at the scale of its column
"""


def test():
    """
    Write prices with trailing zeros, and check they read back with all the digits of their column
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price, to the cent
        price = pyre.db.decimal(precision=7, scale=2)

    # connect to a database in memory
    db = pyre.db.sqlite(name="decimals").attach()
    # make the table
    db.createTable(Item)
    # write a price that sqlite keeps as a floating point number, and one it keeps as an integer
    db.insert(Item.pyre_immutable(sku=1, price="2.10"), Item.pyre_immutable(sku=2, price="120.00"))
    # read them back, by their text, since a number with fewer digits is equal to them
    prices = [str(row.price) for row in db.select(Item)]
    # they have the digits of the column
    assert prices == ["2.10", "120.00"], prices
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
