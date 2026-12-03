#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that asking a contact list in a sqlite file to start its server says there is none
"""


def test():
    """
    Ask a contact list in a sqlite file to start its server, and check the warning
    """
    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="sqlite_serverless.store", database="sqlite_serverless.sql")
    # and the book that keeps it
    book = contacts.book(name="sqlite_serverless", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # and the journal
    import journal

    # the warning goes to a file named after this driver, kept for inspection
    journal.warning("contacts.stores.sqlite").device = journal.file(path="sqlite_serverless.log")
    # ask for the server to start
    book.start()
    # let go of the file of the warnings
    journal.warning("contacts.stores.sqlite").device = journal.trash()
    # read it
    with open("sqlite_serverless.log") as stream:
        # all of it
        report = stream.read()
    # it says there is no server
    assert "has no server to start" in report, report
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
