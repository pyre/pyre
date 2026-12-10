#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check the statement postgres builds to remove a constraint, by name, from a table that exists
"""


def test():
    """
    Remove the constraint the server named after the source and the unit, and check the statement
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

    # make a mill that speaks the dialect of postgres
    mill = pyre.db.backends.postgres.mill(name="change_constraint_drop")
    # build the statement
    statement = tuple(mill.dropConstraint(table=Harvest, name="harvests_source_unit_key"))
    # and check it
    assert statement == (
        "ALTER TABLE harvests DROP CONSTRAINT harvests_source_unit_key;",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
