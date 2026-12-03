#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that two tests for NULL combine through a conjunction
"""


def test():
    """
    Join two tests for NULL with {&}, and check the rendering
    """
    # access the package
    import pyre.db

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the name
        name = pyre.db.str()
        # the track
        track = pyre.db.int()
        # and the frame
        frame = pyre.db.int()

    # make a mill
    mill = pyre.db.backends.standard.mill(name="predicates")
    # the granules whose track and frame are both unknown
    predicate = pyre.db.isNull(Granule.track) & pyre.db.isNull(Granule.frame)
    # render it as a check of the table would
    text = mill.expression(root=predicate, context=Granule)
    # and check it
    assert text == "(track IS NULL) AND (frame IS NULL)", text
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
