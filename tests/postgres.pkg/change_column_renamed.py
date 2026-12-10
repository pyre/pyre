#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a column renamed after the field that replaces it keeps its values
"""


def test():
    """
    Rename the column of the kinds of a table of readings, and read the values back under the new
    name
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the readings before the change
    class Before(pyre.db.table, id="pyre_change_renamed"):
        """
        Readings, by kind
        """

        # what a reading covers
        kind = pyre.db.str().notNull()

    # and after it
    class After(pyre.db.table, id="pyre_change_renamed"):
        """
        Readings, by unit
        """

        # what a reading covers
        unit = pyre.db.str().notNull()

    # connect
    db = pyre.db.postgres(name="change_column_renamed").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table as it was
        db.createTable(Before)
        # with a reading
        db.insert(Before.pyre_immutable(kind="rslc"))
        # rename the column
        db.renameColumn(table=After, name="kind", field=After.unit.field)
        # the reading
        rows = [tuple(row) for row in db.execute("SELECT unit FROM pyre_change_renamed")]
        # keeps its value under the new name
        assert rows == [("rslc",)], rows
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
