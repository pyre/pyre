#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table with a reference to a table whose primary key is made of several fields is
refused past the firewall, since the reference has no type
"""


def test():
    """
    Declare a reference to a table with a key of two fields past the firewall, and check that
    making the table is refused
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the firewall
    channel = journal.firewall("pyre.db")
    # is not fatal
    channel.fatal = False
    # and its report goes nowhere
    channel.device = journal.trash()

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

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="reference")
    # attempt to
    try:
        # build the statement that makes the table
        tuple(mill.createTable(table=Order))
    # which is refused, since the column has no type
    except pyre.db.exceptions.InterfaceError as error:
        # with a report that names the column
        assert "column 'offer'" in str(error), str(error)
    # if it isn't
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
