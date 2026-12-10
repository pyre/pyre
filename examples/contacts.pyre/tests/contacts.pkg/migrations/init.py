#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a contact list made from nothing records the version its declarations reach
"""


def test():
    """
    Make a contact list, and ask it for its version
    """
    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="init.store", database="init.sql")
    # and the book that keeps it
    book = contacts.book(name="init", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()

    # make the database and its tables
    book.init()
    # it records the version of the declarations
    assert book.version() == {"recorded": 2, "declared": 2}, book.version()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
