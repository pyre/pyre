#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that one insert puts in more values than postgres lets a statement carry, and that they
all arrive
"""


def test():
    """
    Insert forty thousand records of two values each, and count them
    """
    # access the package
    import pyre.db

    # a table of readings
    class Reading(pyre.db.table, id="pyre_insert_capacity"):
        """
        Readings
        """

        # the key
        id = pyre.db.int().primary()
        # and the value
        value = pyre.db.int()

    # how many there are: their values are more than the sixty five thousand a statement carries
    count = 40000

    # connect
    db = pyre.db.postgres(name="capacity").attach()
    # make the table
    db.createTable(Reading)
    # carefully
    try:
        # insert the readings, at once
        db.insert(*(Reading.pyre_immutable(id=index, value=2 * index) for index in range(count)))
        # they are all there
        rows = list(db.select(Reading))
        # every one of them
        assert len(rows) == count, len(rows)
        # with its value
        assert all(row.value == 2 * row.id for row in rows)
    # either way
    finally:
        # leave nothing behind
        db.dropTable(Reading)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
