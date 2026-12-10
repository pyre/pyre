#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a column that insists on a value can be added to a table with rows: added without
insisting, given a value in the rows there already, and then made to insist
"""


def test():
    """
    Add the column of the days to a table of readings with rows, and read it back
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the readings before the change
    class Before(pyre.db.table, id="pyre_change_filled"):
        """
        Readings, without their days
        """

        # what a reading covers
        unit = pyre.db.str().notNull()

    # and after it
    class After(pyre.db.table, id="pyre_change_filled"):
        """
        Readings, with their days
        """

        # what a reading covers
        unit = pyre.db.str().notNull()
        # and its day
        day = pyre.db.date().notNull()

    # connect
    db = pyre.db.postgres(name="change_column_filled").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table as it was
        db.createTable(Before)
        # with two readings
        db.insert(Before.pyre_immutable(unit="rslc"), Before.pyre_immutable(unit="gcov"))
        # add the column without insisting on a value
        db.addColumn(table=After, field=After.day.field, required=False)
        # give the readings there already their day
        db.fillColumn(table=After, field=After.day.field, value="2026-12-10")
        # and make the column insist on one
        db.requireColumn(table=After, field=After.day.field)
        # the days of the readings
        days = {
            unit: day for unit, day in db.execute("SELECT unit, day::text FROM pyre_change_filled")
        }
        # are the one they were given
        assert days == {"rslc": "2026-12-10", "gcov": "2026-12-10"}, days
        # and the column insists on a value
        ((required,),) = db.execute(
            "SELECT attnotnull FROM pg_attribute"
            " WHERE attrelid = 'pyre_change_filled'::regclass AND attname = 'day'"
        )
        # as the server records it
        assert required in (True, "t"), required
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
