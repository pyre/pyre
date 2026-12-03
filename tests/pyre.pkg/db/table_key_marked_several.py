#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table that marks several columns as its primary key fires a firewall that names
them
"""


def test():
    """
    Mark two columns as the key, and check the declaration is refused
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # declare a table with two marked columns
        class Visit(pyre.db.table, id="visits"):
            # the year
            year = pyre.db.int().primary()
            # and the month
            month = pyre.db.int().primary()

    # which must fail
    except journal.FirewallError as error:
        # with a report that names both columns
        assert "'year', 'month'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the declaration was accepted
        assert False, "the declaration was accepted"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
