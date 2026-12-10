#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a contact list at the first version of its tables is taken to the second, which indexes
the people by their name, and then holds its tables as they are declared
"""


def test():
    """
    Make a contact list as the first version had it, and migrate it
    """
    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="migrate.store", database="migrate.sql")
    # and the book that keeps it
    book = contacts.book(name="migrate", store=store)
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
    # migrate the contact list
    assert book.migrate() == (2,)
    # it records the second version
    assert book.version() == {"recorded": 2, "declared": 2}, book.version()
    # connect again
    server = store.server().attach()
    # the tables do not differ from their declarations
    assert book.history.differences(server=server) == []
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
