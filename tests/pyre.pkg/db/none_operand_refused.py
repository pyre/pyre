#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that {None} as an operand of an expression other than a comparison for equality fires a
firewall
"""


def test():
    """
    Render a test of whether a price is less than {None}, and check it is refused
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price
        price = pyre.db.int()

    # an ordering against nothing
    expression = Item.price < None
    # make a mill
    mill = pyre.db.sql(name="none_operand_refused")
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
        assert "'None' is not a value an expression can use" in "\n".join(error.page), error.page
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
