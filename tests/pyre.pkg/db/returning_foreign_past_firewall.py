#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a request for the fields of another table among the rows an insert adds is
refused past its firewall, before anything is inserted
"""


def test():
    """
    Insert a granule asking for a field of another table, and check the insert is refused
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

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the key
        id = pyre.db.int().primary()
        # and the name
        name = pyre.db.str()

    # and a table of products
    class Product(pyre.db.table, id="products"):
        # the key
        id = pyre.db.int().primary()

    # connect to a database in memory
    db = pyre.db.sqlite(name="returning").attach()
    # make the table of granules
    db.createTable(Granule)
    # attempt to
    try:
        # insert a granule, asking for the key of a product
        db.insert(Granule.pyre_immutable(id=1, name="first"), returning=Product.id)
    # which is refused
    except pyre.db.exceptions.InterfaceError as error:
        # with an explanation that names the table of the fields
        assert "'products'" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "the insert was not refused"
    # and nothing was inserted
    assert list(db.select(Granule)) == []
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
