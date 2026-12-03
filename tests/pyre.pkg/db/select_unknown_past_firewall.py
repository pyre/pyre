#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a selection of something that is neither a table nor a query is refused past its
firewall
"""


def test():
    """
    Select from a number, and check the selection is refused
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

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="selections")
    # attempt to
    try:
        # select from a number
        tuple(mill.select(query=42))
    # which is refused
    except pyre.db.exceptions.InterfaceError as error:
        # with an explanation that names it
        assert "42" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "the selection was not refused"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
