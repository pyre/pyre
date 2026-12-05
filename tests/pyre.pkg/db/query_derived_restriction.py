#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query derived from another restricts its rows through the aliases of its base
"""


def test():
    """
    Derive a query that keeps the large granules, and check the statement
    """
    # access the package
    import pyre.db

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the name
        name = pyre.db.str()
        # and the size
        size = pyre.db.int()

    # the names of the granules
    class Named(pyre.db.query, granule=Granule):
        # the name of the granule
        name = granule.name

    # the names of the large ones, through the alias of the base
    class Large(Named):
        # the granules above a size
        where = granule.size > 100

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="derived")
    # build the statement
    statement = tuple(mill.select(Large))
    # and check it
    assert statement == (
        "SELECT",
        "    granule.name AS name",
        "  FROM",
        "    granules AS granule",
        "  WHERE",
        "    ((granule.size) > (100));",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
