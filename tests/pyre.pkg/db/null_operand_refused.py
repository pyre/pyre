#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that {pyre.db.null} as an operand of an expression other than a comparison for equality
fires a firewall
"""


def test():
    """
    Render the sum of a price and {pyre.db.null}, and check it is refused
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price
        price = pyre.db.int()

    # an arithmetic with the keyword
    expression = Item.price + pyre.db.null
    # make a mill
    mill = pyre.db.sql(name="null_operand_refused")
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
        # with a report that says what is wrong
        assert "'pyre.db.null' is a keyword of statements" in "\n".join(error.page), error.page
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
