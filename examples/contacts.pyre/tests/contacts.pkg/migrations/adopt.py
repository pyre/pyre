#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a contact list whose tables are as they are declared, but which records no version, is
adopted at the version of its declarations when it is migrated
"""


def test():
    """
    Make the tables of a contact list without recording a version, and migrate it
    """
    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="adopt.store", database="adopt.sql")
    # and the book that keeps it
    book = contacts.book(name="adopt", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()

    # make the database
    store.init()
    # connect
    server = store.server().attach()
    # make the tables, without recording their version
    for table in book.tables:
        # each one after the ones it refers to
        server.createTable(table=table)
    # let go
    server.detach()
    # the contact list records no version
    assert book.version()["recorded"] is None, book.version()
    # migrating it adopts it
    assert book.migrate() == (2,)
    # at the version of its declarations
    assert book.version()["recorded"] == 2, book.version()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
