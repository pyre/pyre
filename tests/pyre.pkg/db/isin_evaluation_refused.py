#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a test of membership is not decided in python
"""


def test():
    """
    Evaluate a test of membership, and check that it is refused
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

    # the granules of a few frames
    expression = pyre.db.isIn(Granule.frame, (1, 2))
    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db.evaluation").device = journal.trash()

    # attempt to
    try:
        # evaluate it for a value
        expression.evaluator(1)
    # which must fail
    except journal.FirewallError as error:
        # with a report that names what it is
        assert "a test of membership" in "\n".join(error.page), error.page
        # and the value
        assert "1" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the evaluation was not refused
        assert False, "the evaluation was not refused"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
