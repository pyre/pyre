#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the creation of an index the table does not declare is refused past its firewall
"""


def test():
    """
    Create an index that the table does not declare, and check it is refused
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

    # make a mill that speaks the dialect of postgres
    mill = pyre.db.backends.postgres.mill(name="indexes")
    # attempt to
    try:
        # build the statement
        tuple(mill.createIndex(table=Granule, name="names"))
    # which is refused
    except pyre.db.exceptions.InterfaceError as error:
        # with an explanation that names the index
        assert "'names'" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "the index was made"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
