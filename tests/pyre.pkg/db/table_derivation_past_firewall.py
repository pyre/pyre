#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table that declares a derived field past the firewall is made of its columns alone
"""


def test():
    """
    Declare a table with a derived field past the firewall, and check what it holds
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

    # a table of temperature ranges
    class Spread(pyre.db.table, id="spreads"):
        # the low
        low = pyre.db.int()
        # the high
        high = pyre.db.int()
        # and their difference, which belongs to a query
        width = high - low

    # the table holds its columns
    assert tuple(field.name for field in Spread.pyre_fields) == ("low", "high"), Spread.pyre_fields
    # and nothing derived from them
    assert Spread.pyre_derivations == (), Spread.pyre_derivations
    # so its rows hold one value per column
    assert tuple(Spread.pyre_immutable(low=1, high=5)) == (1, 5)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
