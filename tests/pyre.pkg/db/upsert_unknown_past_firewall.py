#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an insert that asks for an unknown treatment of the rows that are there already is
a plain insert past its firewall
"""


def test():
    """
    Insert a granule asking for an unknown treatment of existing rows, and check the statement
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

    # make a mill that speaks the dialect of postgres
    mill = pyre.db.backends.postgres.mill(name="upserts")
    # build the statement
    statement = tuple(
        mill.insertRecords(Granule.pyre_immutable(id=1, name="first"), existing="merge")
    )
    # it says nothing about the rows that are there already
    assert not any("ON CONFLICT" in line for line in statement), statement
    # and inserts the granule
    assert statement[0] == "INSERT INTO granules", statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
