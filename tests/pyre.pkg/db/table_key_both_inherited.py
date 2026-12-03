#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table that marks a column as its primary key, when a base declares one, fires a
firewall
"""


def test():
    """
    Derive a table with a marked column from a mixin with a key, and check it is refused
    """
    # access the package
    import pyre.db

    # a mixin with a key
    class Entry(pyre.db.table):
        # the key
        id = pyre.db.int()

    # declared field by field
    Entry.pyre_primaryKey(Entry.id)

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # derive a table that marks another column
        class Email(Entry, id="emails"):
            # the address
            address = pyre.db.str().primary()

    # which must fail
    except journal.FirewallError as error:
        # with a report that names the table
        assert "'emails'" in "\n".join(error.page), error.page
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
