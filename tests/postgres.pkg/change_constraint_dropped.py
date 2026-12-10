#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a constraint removed by name from a table no longer refuses the rows it used to
"""


def test():
    """
    Remove the requirement that each unit of an archive be read once, and insert a reading twice
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the readings, each unit read once
    class Harvest(pyre.db.table, id="pyre_change_constraint"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # each unit of an archive is read once
    Harvest.pyre_unique(Harvest.source, Harvest.unit)

    # connect
    db = pyre.db.postgres(name="change_constraint_dropped").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Harvest)
        # remove the constraint, under the name the server gave it
        db.dropConstraint(table=Harvest, name="pyre_change_constraint_source_unit_key")
        # read a unit twice
        db.insert(
            Harvest.pyre_immutable(source="ops", unit="rslc"),
            Harvest.pyre_immutable(source="ops", unit="rslc"),
        )
        # both readings
        ((count,),) = db.execute("SELECT count(*) FROM pyre_change_constraint")
        # are there
        assert int(count) == 2, count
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
