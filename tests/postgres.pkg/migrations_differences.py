#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history finds the ways the tables of a postgres database differ from their
declarations, making the declared tables in a scratch schema that leaves nothing behind
"""


def test():
    """
    Hold the readings as they were, compare them with their declarations, and look for what the
    comparison made
    """
    # access the package
    import pyre.db

    # the readings, as the database holds them
    class Held(pyre.db.table, id="pyre_differences_harvests"):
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
    class Harvest(pyre.db.table, id="pyre_differences_harvests"):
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
    Harvest.pyre_unique(Harvest.source, Harvest.unit, Harvest.day, name="pyre_differences_daily")

    # and the archives, which the database does not hold
    class Archive(pyre.db.table, id="pyre_differences_archives"):
        """
        Archives
        """

        # the name
        name = pyre.db.str().primary()

    # their history
    history = pyre.db.migrations.history(name="readings", tables=[Archive, Harvest])

    # the exception that ends the block, which takes everything with it
    class Stop(Exception):
        """
        Exception raised to end the transaction block
        """

    # connect
    db = pyre.db.postgres(name="migrations_differences").attach()
    # the ways the database differs
    differences = None
    # the schemas left after the comparison
    schemas = None
    # carefully
    try:
        # in a transaction block
        with db:
            # make the readings as the database holds them
            db.createTable(Held)
            # compare them with their declarations
            differences = [
                (each.table, each.subject, each.name, each.change)
                for each in history.differences(server=db)
            ]
            # the scratch schemas left behind
            schemas = db.execute("SELECT nspname FROM pg_namespace WHERE nspname = 'pyre_scratch'")
            # the readings are still there
            assert db.describe(Held) is not None
            # and end the block, which rolls back everything
            raise Stop()
    # the end of the block
    except Stop:
        # leaves nothing behind
        pass
    # the comparison leaves no schema behind
    assert not list(schemas), schemas
    # and finds the table the database lacks, the column of the days it lacks and the one of the
    # states it has, the unique group it lacks, and the index of the states it has
    assert differences == [
        ("pyre_differences_archives", "table", "pyre_differences_archives", "missing"),
        ("pyre_differences_harvests", "column", "day", "missing"),
        ("pyre_differences_harvests", "column", "state", "extra"),
        ("pyre_differences_harvests", "constraint", "pyre_differences_daily", "missing"),
        ("pyre_differences_harvests", "index", "pyre_differences_harvests_state_index", "extra"),
    ], differences
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
