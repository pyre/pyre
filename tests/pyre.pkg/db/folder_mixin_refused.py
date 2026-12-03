#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a folder server refuses to make a table without an id, and leaves no file for it
"""


def test():
    """
    Make a mixin in a folder, and check it is refused
    """
    # externals
    import os

    # access the package
    import pyre.db

    # the period an entry is in effect, for the tables derived from it
    class Temporary(pyre.db.table):
        # when it takes effect
        effective = pyre.db.date()
        # and when it lapses
        until = pyre.db.date()

    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # the folder, named after this driver and kept for inspection
    folder = "folder_mixin_refused"
    # attach a server to it
    db = pyre.db.folder(name="folder_mixin_refused", path=folder).attach()
    # attempt to
    try:
        # make the mixin
        db.createTable(Temporary)
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the mixin
        assert "'Temporary'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the table was made anyway
        assert False, "the mixin was made"
    # and there is no file for it
    assert not os.path.exists(os.path.join(folder, "Temporary.tsv")), os.listdir(folder)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
