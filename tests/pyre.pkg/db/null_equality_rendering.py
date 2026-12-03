#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a comparison of a field with {pyre.db.null} whose firewall is not fatal is rendered as
it was written, which holds for no row
"""


def test():
    """
    Render a test of whether a price equals {NULL} past its firewall
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price
        price = pyre.db.int()

    # a comparison with the keyword
    predicate = Item.price == pyre.db.null
    # make a mill
    mill = pyre.db.sql(name="null_equality_rendering")
    # and get the journal
    import journal

    # the firewall
    channel = journal.firewall("pyre.db")
    # is not fatal
    channel.fatal = False
    # and its report goes nowhere
    channel.device = journal.trash()

    # render the comparison
    text = mill.expression(root=predicate, context=Item)
    # it is the comparison with the keyword
    assert text == "(price) = (NULL)", text
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
