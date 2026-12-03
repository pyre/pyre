#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table that marks a column as its primary key and declares one as well fires a
firewall
"""


def test():
    """
    Declare a key for a table with a marked column, and check it is refused
    """
    # access the package
    import pyre.db

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the key
        id = pyre.db.int().primary()
        # and the name
        name = pyre.db.str()

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # declare another key
        Granule.pyre_primaryKey(Granule.name)
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the table
        assert "'granules'" in "\n".join(error.page), error.page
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
