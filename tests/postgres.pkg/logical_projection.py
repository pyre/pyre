#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres hands back the conjunction and the disjunction of two comparisons selected
as columns as truths
"""


def test():
    """
    Select whether each count is in a range, and whether it is outside it
    """
    # access the package
    import pyre.db

    # a table of readings
    class Reading(pyre.db.table, id="pyre_logical_projection"):
        """
        Counts
        """

        # the key
        id = pyre.db.int().primary()
        # and the count
        count = pyre.db.int()

    # whether each count is between five and ten
    class Ranged(pyre.db.query, reading=Reading):
        """
        Whether each count is in the range from five to ten, or outside it
        """

        # the key
        id = reading.id
        # whether the count is in the range
        inside = (reading.count >= 5) & (reading.count <= 10)
        # and whether it is outside it
        outside = (reading.count < 5) | (reading.count > 10)
        # in the order of the keys
        order = (id,)

    # connect
    db = pyre.db.postgres(name="logical").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Reading)
        # with a count below the range, one in it, and one above it
        db.insert(
            Reading.pyre_immutable(id=1, count=2),
            Reading.pyre_immutable(id=2, count=7),
            Reading.pyre_immutable(id=3, count=12),
        )
        # read the outcomes
        found = [(row.inside, row.outside) for row in db.select(Ranged)]
        # they are the ones python makes
        assert found == [(False, True), (True, False), (False, True)], found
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
