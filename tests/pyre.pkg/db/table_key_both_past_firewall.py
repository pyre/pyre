#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the declared primary key of a table that also marks a column is its key, past
the firewall
"""


def test():
    """
    Declare a key for a table with a marked column past the firewall, and ask for it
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

    # with another key
    Granule.pyre_primaryKey(Granule.name)
    # which is the key
    assert Granule.pyre_key() == (Granule.name.field,), Granule.pyre_key()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
