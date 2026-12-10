#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a check added to a table that exists refuses a row that fails it
"""


def test():
    """
    Require the attempts to be counted from zero, and insert a reading with a negative count
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the readings
    class Harvest(pyre.db.table, id="pyre_change_checks"):
        """
        Readings
        """

        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int()

    # connect
    db = pyre.db.postgres(name="change_check_added").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Harvest)
        # require the attempts to be counted from zero
        db.addCheck(table=Harvest, check=Harvest.attempts >= 0, name="counted")
        # attempt to
        try:
            # record a reading with a negative count
            db.insert(Harvest.pyre_immutable(unit="rslc", attempts=-1))
        # which must fail
        except exceptions.IntegrityError as error:
            # naming the check
            assert error.constraint == "counted", error.constraint
        # if it doesn't
        else:
            # the check was not added
            assert False, "a reading with a negative count was accepted"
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
