#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query whose restriction uses the field of a table it does not name is refused, with
a report that names the table
"""


def test():
    """
    Render a query that restricts its rows by a field of a table it does not name, and check it
    is refused
    """
    # access the package
    import pyre.db

    # a table of items
    class Item(pyre.db.table, id="items"):
        # the key
        sku = pyre.db.int().primary()
        # and the price
        price = pyre.db.int()

    # a table of stores
    class Store(pyre.db.table, id="stores"):
        # the key
        id = pyre.db.int().primary()
        # and the name
        name = pyre.db.str()

    # the prices of the items, restricted by a table the query does not name
    class Prices(pyre.db.query, item=Item):
        # the price
        price = item.price
        # of the items of one store
        where = Store.id == 1

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="unnamed")
    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # build the statement
        statement = tuple(mill.select(Prices))
    # which must fail
    except journal.FirewallError as error:
        # whose report names the table
        assert "'stores'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the statement was built anyway
        assert False, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
