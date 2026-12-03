#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table without an id is not made past its firewall
"""


def test():
    """
    Make a mixin past its firewall, and check it is refused
    """
    # access the package
    import pyre.db

    # the period an entry is in effect, for the tables derived from it
    class Temporary(pyre.db.table):
        # when it takes effect
        effective = pyre.db.date()
        # and when it lapses
        until = pyre.db.date()

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="mixins")
    # and get the journal
    import journal

    # the firewall
    channel = journal.firewall("pyre.db")
    # is not fatal
    channel.fatal = False
    # and its report goes nowhere
    channel.device = journal.trash()

    # attempt to
    try:
        # build the statement
        statement = tuple(mill.createTable(table=Temporary))
    # which is refused
    except pyre.db.exceptions.InterfaceError as error:
        # with an explanation that names the mixin
        assert "'Temporary'" in error.diagnostic, error.diagnostic
    # if it doesn't
    else:
        # the statement was built anyway
        assert False, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
