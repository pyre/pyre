#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite lends a database of its own in memory for scratch tables, which vanishes once the
block is over and leaves the database of the server alone
"""


def test():
    """
    Make a table in the scratch database, and look for it there and in the database of the server
    """
    # access the package
    import pyre.db

    # a table of readings
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # what a reading covers
        unit = pyre.db.str()

    # connect to a database in memory
    db = pyre.db.sqlite(name="scratch").attach()
    # borrow a scratch database
    with db.scratch() as scratch:
        # make the table there
        scratch.createTable(Harvest)
        # where it is
        assert scratch.describe(Harvest) is not None
        # but not in the database of the server
        assert db.describe(Harvest) is None
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
