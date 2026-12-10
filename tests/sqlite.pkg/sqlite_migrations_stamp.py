#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history records the version of its tables in a database, which then has nothing to
catch up on
"""


def test():
    """
    Make the tables of a history at its first version, record it, and read it back
    """
    # access the package
    import pyre.db

    # the readings, as they were first declared
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # their history, at its first version
    history = pyre.db.migrations.history(name="readings", tables=[Harvest])
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_stamp").attach()

    # make the table
    db.createTable(Harvest)
    # record the version of the history
    assert history.stamp(server=db) == 1
    # which the database now records
    assert history.recorded(server=db) == 1
    # so there is nothing to catch up on
    assert history.pending(server=db) == ()
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
