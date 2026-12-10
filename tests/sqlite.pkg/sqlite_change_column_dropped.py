#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite removes a column by name from a table that exists
"""


def test():
    """
    Remove the column of the states from a table of readings, and list the columns left
    """
    # access the package
    import pyre.db

    # the readings before the change
    class Before(pyre.db.table, id="harvests"):
        """
        Readings, with their states
        """

        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how it ended
        state = pyre.db.str()

    # and after it
    class After(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # what a reading covers
        unit = pyre.db.str().notNull()

    # connect to a database in memory
    db = pyre.db.sqlite(name="change_column_dropped").attach()
    # make the table as it was
    db.createTable(Before)
    # remove the column
    db.dropColumn(table=After, name="state")
    # the columns left
    columns = [row[1] for row in db.execute("PRAGMA table_info(harvests)").fetchall()]
    # are the ones the table declares now
    assert columns == ["unit"], columns
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
