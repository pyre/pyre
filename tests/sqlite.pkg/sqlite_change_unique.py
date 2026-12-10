#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the unique index sqlite adds for a group of columns of a table that exists refuses two
rows that share their values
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
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # connect to a database in memory
    db = pyre.db.sqlite(name="change_unique").attach()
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
    except exceptions.IntegrityError:
        # as it should
        pass
    # if it doesn't
    else:
        # the index was not added
        assert False, "a unit was read twice"
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
