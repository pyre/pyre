#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that rendering a comparison of a field for inequality with {pyre.db.null} fires a firewall
that names {isNotNull}
"""


def test():
    """
    Render a test of whether a price differs from {NULL}, and check it is refused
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
    predicate = Item.price != pyre.db.null
    # make a mill
    mill = pyre.db.sql(name="null_inequality")
    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # render the comparison
        mill.expression(root=predicate, context=Item)
    # which must fail
    except journal.FirewallError as error:
        # with a report that says what to write instead
        assert "pyre.db.isNotNull" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the comparison was not refused
        assert False, "the comparison with NULL was not refused"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
