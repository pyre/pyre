#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite has no layout for a table it does not hold
"""


def test():
    """
    Describe a table that was never made
    """
    # access the package
    import pyre.db

    # a table that is never made
    class Missing(pyre.db.table, id="missing"):
        """
        A table that is never made
        """

        # a column
        name = pyre.db.str()

    # connect to a database in memory
    db = pyre.db.sqlite(name="describe_missing").attach()
    # the table has no layout
    assert db.describe(Missing) is None
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
