#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite reads a fixed point number with more digits than its column keeps rounded to
the scale of the column, a half away from zero, as postgres rounds it when it is written
"""


def test():
    """
    Write prices with a digit past the cent, and check they read back rounded to the cent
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
    # write two prices halfway between cents, and one below the half, which sqlite keeps whole
    db.insert(
        Item.pyre_immutable(sku=1, price="2.105"),
        Item.pyre_immutable(sku=2, price="-2.105"),
        Item.pyre_immutable(sku=3, price="2.104"),
    )
    # read them back, by their text
    prices = [str(row.price) for row in db.select(Item)]
    # the halves round away from zero, and the rest to the nearest cent
    assert prices == ["2.11", "-2.11", "2.10"], prices
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
