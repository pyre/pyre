#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that records merged by standard SQL whose values do not fit beside one statement are
merged by as many statements as it takes, each with its own values
"""


def test():
    """
    Merge three granules of two values each, four values to a statement
    """
    # access the package
    import pyre.db

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the key
        id = pyre.db.int().primary()
        # and the name
        name = pyre.db.str()

    # three granules
    records = tuple(Granule.pyre_immutable(id=index, name=f"g{index}") for index in range(3))
    # make a mill that speaks standard SQL, which merges the rows that may be there already
    mill = pyre.db.backends.standard.mill(name="upserts")
    # and a place for the values of a statement that holds four of them
    parameters = mill.parameters(capacity=4)
    # the statements, with their values
    statements = []
    # built one at a time
    for statement in mill.insertStatements(*records, existing="keep", parameters=parameters):
        # each with the values collected once it is whole
        statements.append((statement[3:5], parameters.drain()))
    # two granules fit in each statement, so it takes two
    assert len(statements) == 2, statements
    # the first merges the first two granules
    assert statements[0] == (
        ("      (?, ?),", "      (?, ?)"),
        (0, "g0", 1, "g1"),
    ), statements[0]
    # and the second merges the last one
    assert statements[1] == (
        ("      (?, ?)", "  ) AS incoming (id, name)"),
        (2, "g2"),
    ), statements[1]
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
