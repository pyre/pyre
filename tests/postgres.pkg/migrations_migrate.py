#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history takes a table with rows through a step that adds a column that insists on a
value, gives the rows there already one, and replaces a unique group with a larger one
"""


def test():
    """
    Make a ledger of readings keyed by archive and unit, with a row, and migrate it to one keyed by
    archive, unit and day
    """
    # access the package
    import pyre.db

    # the ledger, as it was first declared: a reading for each unit of an archive
    class Harvest(pyre.db.table, id="pyre_migrations_harvests"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # each unit of an archive is read once
    Harvest.pyre_unique(Harvest.source, Harvest.unit)

    # the ledger, as the second step declares it: with the day of each unit
    class Daily(pyre.db.table, id="pyre_migrations_harvests"):
        """
        Readings, by day
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and its day
        day = pyre.db.date().notNull()

    # its history: the second version reads each unit once a day
    history = pyre.db.migrations.history(
        name="pyre_migrations_ledger",
        tables=[Harvest],
        steps={
            2: [
                pyre.db.migrations.addColumn(table=Daily, field=Daily.day, fill="2026-12-10"),
                pyre.db.migrations.dropConstraint(
                    table=Daily, name="pyre_migrations_harvests_source_unit_key"
                ),
                pyre.db.migrations.addUnique(
                    table=Daily, fields=(Daily.source, Daily.unit, Daily.day)
                ),
            ]
        },
    )

    # the exception that ends the block, which takes everything with it
    class Stop(Exception):
        """
        Exception raised to end the transaction block
        """

    # connect
    db = pyre.db.postgres(name="migrations_migrate").attach()
    # the layout of the ledger after the migration
    layout = None
    # the version it reached
    version = None
    # carefully
    try:
        # in a transaction block
        with db:
            # make the ledger as it first was
            db.createTable(Harvest)
            # with a reading
            db.insert(Harvest.pyre_immutable(source="ops", unit="rslc"))
            # record its version
            history.stamp(server=db, version=1)
            # migrate it
            history.migrate(server=db)
            # describe it
            layout = db.describe(Daily)
            # and read its version
            version = history.recorded(server=db)
            # and end the block, which rolls back everything
            raise Stop()
    # the end of the block
    except Stop:
        # leaves nothing behind
        pass
    # the ledger reached the second version
    assert version == 2, version
    # the column of the days insists on a value
    assert layout.column("day").required, layout.column("day")
    # the unique groups of the ledger
    unique = [each.columns for each in layout.constraints if each.kind == "unique"]
    # are the larger one alone
    assert unique == [("source", "unit", "day")], unique
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
