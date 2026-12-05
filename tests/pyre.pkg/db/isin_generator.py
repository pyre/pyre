#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a test of membership whose values come from a generator writes them every time it is
rendered
"""


def test():
    """
    Test a field against the values of a generator, and render the test twice
    """
    # access the package
    import pyre.db

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the name
        name = pyre.db.str()
        # and the track
        track = pyre.db.int()

    # make a mill
    mill = pyre.db.backends.standard.mill(name="predicates")
    # the granules on the first three tracks, given by a generator
    predicate = pyre.db.isIn(Granule.track, (track for track in range(1, 4)))
    # render it as a check of the table would
    first = mill.expression(root=predicate, context=Granule)
    # and again
    second = mill.expression(root=predicate, context=Granule)
    # both name the values
    assert first == second == "track IN (1, 2, 3)", (first, second)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
