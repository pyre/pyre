#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that records of one shape whose values do not fit beside one statement are inserted by as
many statements as it takes, each within the capacity and each with its own values
"""


def test():
    """
    Insert five readings of two values each, four values to a statement
    """
    # access the package
    import pyre.db

    # a table of readings
    class Reading(pyre.db.table, id="readings"):
        # the city
        city = pyre.db.str()
        # and how many there were
        count = pyre.db.int()

    # five readings, which share a shape
    records = tuple(Reading.pyre_immutable(city=f"city {index}", count=index) for index in range(5))
    # make a mill that speaks the dialect of postgres
    mill = pyre.db.backends.postgres.mill(name="parameters")
    # and a place for the values of a statement that holds four of them
    parameters = mill.parameters(capacity=4)
    # the statements, with their values
    statements = []
    # built one at a time
    for statement in mill.insertStatements(*records, parameters=parameters):
        # each with the values collected once it is whole
        statements.append((statement[-2:], parameters.drain()))
    # two readings fit in each statement, so it takes three
    assert len(statements) == 3, statements
    # the first holds the first two readings
    assert statements[0] == (
        ("    ($1, $2),", "    ($3, $4);"),
        ("city 0", 0, "city 1", 1),
    ), statements[0]
    # the second numbers its placeholders from the first, and holds the next two
    assert statements[1] == (
        ("    ($1, $2),", "    ($3, $4);"),
        ("city 2", 2, "city 3", 3),
    ), statements[1]
    # and the third holds the last one
    assert statements[2] == (("  VALUES", "    ($1, $2);"), ("city 4", 4)), statements[2]
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
