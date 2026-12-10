#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history finds the ways the tables of a database differ from their declarations: the
tables, columns, constraints and indexes it lacks, and the ones it has that the declarations do not
"""


def test():
    """
    Hold the readings as they were, and compare them with their declarations
    """
    # access the package
    import pyre.db

    # the readings, as the database holds them
    class Held(pyre.db.table, id="harvests"):
        """
        Readings, with their states
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how it ended
        state = pyre.db.str()

    # they are found by how they ended
    Held.pyre_index(Held.state)

    # the readings, as they are declared now
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings, by day
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and its day
        day = pyre.db.date().notNull()

    # each unit of an archive is read once a day
    Harvest.pyre_unique(Harvest.source, Harvest.unit, Harvest.day, name="daily")

    # and the archives, which the database does not hold
    class Archive(pyre.db.table, id="archives"):
        """
        Archives
        """

        # the name
        name = pyre.db.str().primary()

    # their history
    history = pyre.db.migrations.history(name="readings", tables=[Archive, Harvest])

    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_differences").attach()
    # make the readings as the database holds them
    db.createTable(Held)

    # the ways the database differs from the declarations
    differences = [
        (each.table, each.subject, each.name, each.change)
        for each in history.differences(server=db)
    ]
    # are the table it lacks, the column of the days it lacks and the one of the states it has, the
    # unique group it lacks, and the index of the states it has
    assert differences == [
        ("archives", "table", "archives", "missing"),
        ("harvests", "column", "day", "missing"),
        ("harvests", "column", "state", "extra"),
        ("harvests", "constraint", "unique (source, unit, day)", "missing"),
        ("harvests", "index", "harvests_state_index", "extra"),
    ], differences

    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
