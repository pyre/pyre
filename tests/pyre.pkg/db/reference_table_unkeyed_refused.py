#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a reference to a table whose primary key is made of several fields fires a firewall
when its table is made
"""


def test():
    """
    Declare a reference to a table with a key of two fields, and check that making the table
    refuses it
    """
    # access the package
    import pyre.db

    # a table of offers
    class Offer(pyre.db.table, id="offers"):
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
    class Order(pyre.db.table, id="orders"):
        # the key
        id = pyre.db.int().primary()
        # and the offer, by the key of its table
        offer = pyre.db.reference(key=Offer)

    # get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="reference")
    # attempt to
    try:
        # build the statement that makes the table
        tuple(mill.createTable(table=Order))
    # which must fail
    except journal.FirewallError as error:
        # with a report that says the sides do not pair up
        assert "pairs each of its fields" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the table was made
        assert False, "the table was made"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
