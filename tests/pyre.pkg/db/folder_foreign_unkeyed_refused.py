#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a folder server refuses to make a table whose foreign key refers to fields that do
not tell the rows of their table apart, and leaves no file for it
"""


def test():
    """
    Make a table with a reference to part of a key in a folder, and check it is refused
    """
    # externals
    import os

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
        # and the quantity
        quantity = pyre.db.int()

    # which refer to the product alone, only part of the key
    Order.pyre_foreignKey(field=Order.product, foreign=Offer.product)

    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # the folder, named after this driver and kept for inspection
    folder = "folder_foreign_unkeyed_refused"
    # attach a server to it
    db = pyre.db.folder(name="folder_foreign_unkeyed_refused", path=folder).attach()
    # attempt to
    try:
        # make the table of orders
        db.createTable(Order)
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the table referred to
        assert "of table 'offers'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the table was made anyway
        assert False, "the table was made"
    # and there is no file for it
    assert not os.path.exists(os.path.join(folder, "orders.tsv")), os.listdir(folder)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
