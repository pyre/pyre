#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an aggregate is not computed in python
"""


def test():
    """
    Evaluate a sum, and check that it is refused
    """
    # access the package
    import pyre.db

    # a table of costs
    class Cost(pyre.db.table, id="costs"):
        # the product
        product = pyre.db.str()
        # and its cost
        cost = pyre.db.int()

    # the sum of the costs
    summary = pyre.db.sum(Cost.cost)
    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db.evaluation").device = journal.trash()

    # attempt to
    try:
        # compute it for a value
        summary.evaluator(42)
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the summary
        assert "the sum of the rows of a group" in "\n".join(error.page), error.page
        # and the value
        assert "42" in "\n".join(error.page), error.page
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
