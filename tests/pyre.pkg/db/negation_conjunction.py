#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a negation combines with a comparison through a conjunction
"""


def test():
    """
    Join a negation and a comparison with {&}, and check the rendering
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
    # the granules of one track, but not of one frame
    predicate = pyre.db.negation(Granule.frame == 3) & (Granule.track == 7)
    # render it as a check of the table would
    text = mill.expression(root=predicate, context=Granule)
    # and check it
    assert text == "(NOT ((frame) = (3))) AND ((track) = (7))", text
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
