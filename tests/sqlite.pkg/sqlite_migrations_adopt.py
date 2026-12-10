#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history adopts a database that holds its tables as they are declared but records no
version of them, at its own version
"""


def test():
    """
    Make the readings as they are declared, without a version, and adopt them
    """
    # access the package
    import pyre.db

    # the readings
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int(default=0)

    # each unit of an archive is read once
    Harvest.pyre_unique(Harvest.source, Harvest.unit)
    # and the readings are found by their attempts
    Harvest.pyre_index(Harvest.attempts)

    # their history, at its second version
    history = pyre.db.migrations.history(
        name="readings", tables=[Harvest], steps={2: [pyre.db.migrations.statement(sql="SELECT 1")]}
    )
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_adopt").attach()

    # make the readings as they are declared
    db.createTable(Harvest)
    # adopt them
    assert history.adopt(server=db) == 2
    # the database records the version of the history
    assert history.recorded(server=db) == 2
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
