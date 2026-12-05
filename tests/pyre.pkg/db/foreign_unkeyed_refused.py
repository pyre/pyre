#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a foreign key to fields that do not tell the rows of their table apart fires a
firewall when the table is made
"""


def test():
    """
    Declare a reference to part of a key, and check that making the table refuses it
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
        # the product
        product = pyre.db.str()
        # the supplier
        supplier = pyre.db.str()
        # and the quantity
        quantity = pyre.db.int()

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # declare a reference to the product alone, which is only part of the key
    Order.pyre_foreignKey(field=Order.product, foreign=Offer.product)
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="foreign")
    # attempt to
    try:
        # build the statement that makes the table
        tuple(mill.createTable(table=Order))
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the table
        assert "of table 'offers'" in "\n".join(error.page), error.page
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
