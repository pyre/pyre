#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query may use the fields of a table under the name of the table itself, when it
names the table under that name
"""


def test():
    """
    Render a query that names a table by its own name and selects its fields directly
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price
        price = pyre.db.int()

    # the prices, from the table under its own name
    class Prices(pyre.db.query, items=Item):
        # the price
        price = Item.price

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="named")
    # build the statement
    statement = tuple(mill.select(Prices))
    # which selects the field from the table
    assert statement == ("SELECT", "    items.price AS price", "  FROM", "    items;"), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
