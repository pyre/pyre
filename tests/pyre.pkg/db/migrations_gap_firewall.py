#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history whose steps skip a version is refused past its firewall
"""


def test():
    """
    Declare a history with steps for the second and the fourth versions
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the firewall
    channel = journal.firewall("pyre.db.migrations")
    # is not fatal
    channel.fatal = False
    # and its report goes nowhere
    channel.device = journal.trash()

    # attempt to
    try:
        # declare a history whose steps skip the third version
        pyre.db.migrations.history(name="readings", tables=[], steps={2: [], 4: []})
    # which is refused
    except pyre.db.exceptions.InterfaceError as error:
        # with an explanation that names the versions
        assert "[2, 4]" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "a history with a gap was declared"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
