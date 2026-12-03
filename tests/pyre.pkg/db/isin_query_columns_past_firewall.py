#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query of several columns that stands for a list of values is rendered as it is
past its firewall, so the server refuses it
"""


def test():
    """
    Test the membership of a field in the rows of a query of two columns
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

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the key
        id = pyre.db.int().primary()
        # and the name
        name = pyre.db.str()

    # the keys and names of some granules
    class Both(pyre.db.query, granule=Granule):
        # the key
        id = granule.id
        # and the name
        name = granule.name

    # the granules among them
    predicate = pyre.db.isIn(Granule.id, Both)
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="isin")
    # render the test
    text = mill.expression(root=predicate, context=Granule)
    # the selection has both columns
    assert text.startswith("id IN (SELECT granule.id AS id, granule.name AS name FROM"), text
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
