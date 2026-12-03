#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a comparison of {pyre.db.null} with a field fires a firewall that names {isNull}
"""


def test():
    """
    Render a test of whether {pyre.db.null} equals a price, and check it is refused
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price
        price = pyre.db.int()

    # the items without a price, the other way around
    expression = pyre.db.null == Item.price
    # make a mill
    mill = pyre.db.sql(name="null_reversed_refused")
    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # render the expression
        text = mill.expression(root=expression, context=Item)
    # which must fail
    except journal.FirewallError as error:
        # with a report that says what to write instead
        assert "pyre.db.isNull" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the expression was rendered anyway
        assert False, text
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
