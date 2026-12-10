#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history takes the tables of a database from the version it records to its own, one step
at a time, keeping their rows
"""


def test():
    """
    Make the readings at their first version, with a row, and migrate them through two steps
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

    # the readings, as the second step declares them: with their attempts
    class Attempts(pyre.db.table, id="harvests"):
        """
        Readings, with their attempts
        """

        # how many times a reading was made
        attempts = pyre.db.int(default=0).notNull()

    # and as the third declares them: by kind
    class Kinds(pyre.db.table, id="harvests"):
        """
        Readings, by kind
        """

        # what a reading covers
        kind = pyre.db.str().notNull()

    # their history: the second version counts the attempts, and the third renames the units
    history = pyre.db.migrations.history(
        name="readings",
        tables=[Harvest],
        steps={
            2: [pyre.db.migrations.addColumn(table=Attempts, field=Attempts.attempts)],
            3: [pyre.db.migrations.renameColumn(table=Kinds, name="unit", field=Kinds.kind)],
        },
    )
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_migrate").attach()
    # make the table as it first was
    db.createTable(Harvest)
    # with a reading
    db.insert(Harvest.pyre_immutable(source="ops", unit="rslc"))
    # and record its version
    history.stamp(server=db, version=1)
    # the database misses the two steps
    assert history.pending(server=db) == (2, 3)
    # migrate it
    assert history.migrate(server=db) == (2, 3)
    # it is at the last version
    assert history.recorded(server=db) == 3
    # and the reading has its attempts, under the new name of its unit
    rows = db.execute("SELECT source, kind, attempts FROM harvests").fetchall()
    # as the steps made them
    assert rows == [("ops", "rslc", 0)], rows
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
