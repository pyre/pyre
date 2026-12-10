#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite requires a group of columns of a table that exists to be unique together with a
unique index, named the way postgres names the constraint
"""


def test():
    """
    Require each unit of an archive to be read once a day, and check the statement
    """
    # access the package
    import pyre.db

    # a table of the readings of an archive
    class Harvest(pyre.db.table, id="harvests"):
        """
        The readings of an archive
        """

        # the key
        id = pyre.db.int().primary()
        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # the day of the unit
        day = pyre.db.date().notNull()
        # and how many times it was read
        attempts = pyre.db.int()

    # make a mill that speaks the dialect of sqlite
    mill = pyre.db.backends.sqlite.mill(name="change_sqlite_unique")
    # build the statement
    statement = tuple(
        mill.addUnique(table=Harvest, fields=(Harvest.source, Harvest.unit, Harvest.day))
    )
    # and check it
    assert statement == (
        "CREATE UNIQUE INDEX harvests_source_unit_day_key ON harvests (source, unit, day);",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
