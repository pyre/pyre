#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table without columns is not made past its firewall
"""


def test():
    """
    Make a table that declares no columns, and check it is refused
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the firewall
    channel = journal.firewall("pyre.db")
    # is not fatal
    channel.fatal = False
    # and its report goes nowhere
    channel.device = journal.trash()

    # a table without columns
    class Empty(pyre.db.table, id="empty"):
        """
        A table that declares nothing
        """

    # make a mill that speaks the dialect of postgres, which would make such a table
    mill = pyre.db.backends.postgres.mill(name="tables")
    # attempt to
    try:
        # build the statement
        tuple(mill.createTable(table=Empty))
    # which is refused
    except pyre.db.exceptions.InterfaceError as error:
        # with an explanation that names the table
        assert "'empty'" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "the table was made"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
