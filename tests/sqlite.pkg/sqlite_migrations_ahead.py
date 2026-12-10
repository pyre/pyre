#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a database whose tables are past the last version of their history cannot be migrated
"""


def test():
    """
    Record a version past the last one the history knows, and ask what the database is missing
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
    db = pyre.db.sqlite(name="migrations_ahead").attach()

    # make the table
    db.createTable(Harvest)
    # record a version the history does not reach
    history.stamp(server=db, version=3)
    # attempt to
    try:
        # find out what the database is missing
        history.pending(server=db)
    # which must fail
    except pyre.db.exceptions.VersionError as error:
        # saying why
        assert error.diagnostic == (
            "the tables of readings are at version 3, past 1, the last version their declarations reach"
        ), error.diagnostic
    # if it doesn't
    else:
        # the database was taken back
        assert False, "a database past its history was given steps to run"
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
