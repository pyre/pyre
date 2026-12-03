#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that making a contact list in a sqlite file makes the file and every table, empty
"""


def test():
    """
    Make a contact list, and read every one of its tables
    """
    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="sqlite_init.store", database="sqlite_init.sql")
    # and the book that keeps it
    book = contacts.book(name="sqlite_init", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # the file is there
    assert store.ready() and store.status()["made"], store.status()
    # connect
    server = store.server().attach()
    # go through the tables
    for table in book.tables:
        # each is there, and empty
        assert list(server.select(table)) == [], table.pyre_name
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
