#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a group of columns required to be unique together refuses two rows that share their
values, under the name the server gives the constraint
"""


def test():
    """
    Require each unit of an archive to be read once, and insert a reading twice
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the readings
    class Harvest(pyre.db.table, id="pyre_change_unique"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # connect
    db = pyre.db.postgres(name="change_unique_added").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Harvest)
        # with a reading
        db.insert(Harvest.pyre_immutable(source="ops", unit="rslc"))
        # require the archive and the unit to be unique together
        db.addUnique(table=Harvest, fields=(Harvest.source, Harvest.unit))
        # attempt to
        try:
            # read the unit again
            db.insert(Harvest.pyre_immutable(source="ops", unit="rslc"))
        # which must fail
        except exceptions.IntegrityError as error:
            # naming the constraint the way the server names it
            assert error.constraint == "pyre_change_unique_source_unit_key", error.constraint
        # if it doesn't
        else:
            # the constraint was not added
            assert False, "a unit was read twice"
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
