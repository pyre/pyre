#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a merge of rows that give no value for their key is written past its firewall, so
the server refuses it
"""


def test():
    """
    Merge a granule that leaves its key to its default, and check the statement is written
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
        id = pyre.db.int().primary().setDefault(0)
        # and the name
        name = pyre.db.str()

    # make a mill that speaks standard SQL, which merges the rows that are there already
    mill = pyre.db.backends.standard.mill(name="merges")
    # build the statement for a granule that gives no value for its key
    statement = tuple(
        mill.insertRecords(
            Granule.pyre_immutable(id=Granule.default, name="first"), existing="replace"
        )
    )
    # it is a merge
    assert statement[0] == "MERGE INTO granules", statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
