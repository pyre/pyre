#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that marking an action of a reference on a column that refers to no table fires a
firewall
"""


def test():
    """
    Mark an action on a column without a reference, and check it is refused
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # mark an action on a column that refers to no table
        pyre.db.int().onDelete(pyre.db.cascade)
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the marker
        assert "'onDelete'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the marker was accepted
        assert False, "the marker was accepted"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
