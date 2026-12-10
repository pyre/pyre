#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite refuses to remove a constraint from a table that exists
"""


def test():
    """
    Remove the constraint named after the source and the unit
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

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
    mill = pyre.db.backends.sqlite.mill(name="change_sqlite_constraint_refused")
    # attempt to
    try:
        # build the statement
        tuple(mill.dropConstraint(table=Harvest, name="harvests_source_unit_key"))
    # which must fail
    except exceptions.NotSupportedError as error:
        # saying why
        assert (
            str(error)
            == "sqlite cannot remove the constraint harvests_source_unit_key from the table harvests, which exists already"
        ), str(error)
    # if it doesn't
    else:
        # the statement was built
        assert False, "the dialect of sqlite built the statement"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
