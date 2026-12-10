#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite adds a column that insists on a value to a table with rows, when the column has a
default to give them
"""


def test():
    """
    Add the column of the attempts, counted from zero, to a table of readings with a row
    """
    # access the package
    import pyre.db

    # the readings before the change
    class Before(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # what a reading covers
        unit = pyre.db.str().notNull()

    # and after it
    class After(pyre.db.table, id="harvests"):
        """
        Readings, with their attempts
        """

        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int(default=0).notNull()

    # connect to a database in memory
    db = pyre.db.sqlite(name="change_column_added").attach()
    # make the table as it was
    db.createTable(Before)
    # with a reading
    db.insert(Before.pyre_immutable(unit="rslc"))
    # add the column
    db.addColumn(table=After, field=After.attempts.field)
    # the reading
    rows = db.execute("SELECT unit, attempts FROM harvests").fetchall()
    # has the default
    assert rows == [("rslc", 0)], rows
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
