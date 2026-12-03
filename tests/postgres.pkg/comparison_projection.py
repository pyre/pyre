#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres hands back the outcome of a comparison selected as a column as a truth
"""


def test():
    """
    Select each of the comparisons of a count with a threshold
    """
    # access the package
    import pyre.db

    # a table of readings
    class Reading(pyre.db.table, id="pyre_comparison_projection"):
        """
        Counts
        """

        # the key
        id = pyre.db.int().primary()
        # and the count
        count = pyre.db.int()

    # how each count compares with ten
    class Compared(pyre.db.query, reading=Reading):
        """
        The comparisons of each count with ten
        """

        # the key
        id = reading.id
        # whether it is ten
        equal = reading.count == 10
        # whether it is not
        different = reading.count != 10
        # whether it is less
        less = reading.count < 10
        # whether it is at most ten
        most = reading.count <= 10
        # whether it is more
        more = reading.count > 10
        # and whether it is at least ten
        least = reading.count >= 10
        # in the order of the keys
        order = (id,)

    # connect
    db = pyre.db.postgres(name="comparisons").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Reading)
        # with a count below the threshold, one at it, and one above it
        db.insert(
            Reading.pyre_immutable(id=1, count=5),
            Reading.pyre_immutable(id=2, count=10),
            Reading.pyre_immutable(id=3, count=15),
        )
        # read the comparisons
        found = [tuple(row)[1:] for row in db.select(Compared)]
        # they are the ones python makes
        assert found == [
            (False, True, True, True, False, False),
            (True, False, False, True, False, True),
            (False, True, False, False, True, True),
        ], found
        # and they are truths
        assert all(type(outcome) is bool for row in found for outcome in row), found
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
