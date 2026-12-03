#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table that declares a field derived from its columns fires a firewall
"""


def test():
    """
    Declare a table with a derived field, and check the declaration is refused
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # declare a table of temperature ranges
        class Spread(pyre.db.table, id="spreads"):
            # the low
            low = pyre.db.int()
            # the high
            high = pyre.db.int()
            # and their difference, which belongs to a query
            width = high - low

    # which must fail
    except journal.FirewallError as error:
        # with a report
        page = "\n".join(error.page)
        # that names the table
        assert "'spreads'" in page, error.page
        # and the field
        assert "'width'" in page, error.page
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
