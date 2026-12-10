#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a contact list moved into another store keeps the version its tables are at
"""


def test():
    """
    Make a contact list at the first version, move it, and ask the copy for its version
    """
    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="move.store", database="move.sql")
    # and the book that keeps it
    book = contacts.book(name="move", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()

    # make the database and its tables
    book.init()
    # connect
    server = store.server().attach()
    # take away the index of the people by their name, which the first version did not have
    server.execute("DROP INDEX people_name_index;")
    # and record the first version
    book.history.stamp(server=server, version=1)
    # let go
    server.detach()
    # another contact list, in a sqlite file of its own
    target = contacts.book(
        name="move.target",
        store=contacts.stores.sqlite(name="move.target.store", database="move.target.sql"),
    )
    # starts from scratch
    target.remove()
    # move the contact list into it
    target.move(source=store)
    # the copy records the version of the original
    assert target.version()["recorded"] == 1, target.version()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
