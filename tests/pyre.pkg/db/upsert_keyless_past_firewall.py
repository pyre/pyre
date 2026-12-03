#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an insert that replaces the rows of a table without a key names no key past its
firewall, so the server refuses it
"""


def test():
    """
    Insert into a table without a key, replacing existing rows, and check the clause names no key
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

    # a table of granules without a key
    class Granule(pyre.db.table, id="granules"):
        # the id
        id = pyre.db.int()
        # and the name
        name = pyre.db.str()

    # make a mill that speaks the dialect of postgres
    mill = pyre.db.backends.postgres.mill(name="upserts")
    # build the statement
    statement = tuple(
        mill.insertRecords(Granule.pyre_immutable(id=1, name="first"), existing="replace")
    )
    # it detects the rows that are there by no column
    assert any(line.strip().startswith("ON CONFLICT () ") for line in statement), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
