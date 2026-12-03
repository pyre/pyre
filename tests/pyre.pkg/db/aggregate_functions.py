#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the summaries of a field are written with the functions of SQL
"""


def test():
    """
    Render the count, the sum, the smallest, the largest and the average of a cost
    """
    # access the package
    import pyre.db

    # a table of costs
    class Cost(pyre.db.table, id="costs"):
        # the product
        product = pyre.db.str()
        # and its cost
        cost = pyre.db.decimal(precision=7, scale=2)

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="aggregates")
    # the summaries, and how they are written
    summaries = (
        (pyre.db.count(Cost.cost), "COUNT(cost)"),
        (pyre.db.sum(Cost.cost), "SUM(cost)"),
        (pyre.db.min(Cost.cost), "MIN(cost)"),
        (pyre.db.max(Cost.cost), "MAX(cost)"),
        (pyre.db.average(Cost.cost), "AVG(cost)"),
    )
    # go through them
    for summary, expected in summaries:
        # render each one
        text = mill.expression(root=summary, context=Cost)
        # and check it
        assert text == expected, (text, expected)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
