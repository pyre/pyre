#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the match of a field against a pattern is not decided in python
"""


def test():
    """
    Evaluate a match, and check that it is refused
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

    # the granules whose name starts with a prefix
    predicate = pyre.db.like(Granule.name, "NISAR%")
    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db.evaluation").device = journal.trash()

    # attempt to
    try:
        # decide the predicate for a value
        predicate.evaluator("GSLC")
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the name
        assert "'GSLC'" in "\n".join(error.page), error.page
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
