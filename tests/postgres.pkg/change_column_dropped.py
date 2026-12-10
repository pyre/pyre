#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a column removed by name from a table is gone from the catalog of the server
"""


def test():
    """
    Remove the column of the states from a table of readings, and look for it in the catalog
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the readings before the change
    class Before(pyre.db.table, id="pyre_change_dropped"):
        """
        Readings, with their states
        """

        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how it ended
        state = pyre.db.str()

    # and after it
    class After(pyre.db.table, id="pyre_change_dropped"):
        """
        Readings
        """

        # what a reading covers
        unit = pyre.db.str().notNull()

    # connect
    db = pyre.db.postgres(name="change_column_dropped").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table as it was
        db.createTable(Before)
        # remove the column
        db.dropColumn(table=After, name="state")
        # the columns the server records for the table
        columns = [
            name
            for (name,) in db.execute(
                "SELECT attname FROM pg_attribute WHERE attrelid = 'pyre_change_dropped'::regclass"
                " AND attnum > 0 AND NOT attisdropped ORDER BY attnum"
            )
        ]
        # are the ones the table declares now
        assert columns == ["unit"], columns
    # either way
    finally:
        # leave nothing behind
        db.execute("ROLLBACK")
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
