#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that loading a new position of an employee writes it over the one the person held in
the company
"""


def test():
    """
    Load the sample, then a new position of one employee, and read the positions back
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="position_changed.store", database="position_changed.sql")
    # and the book that keeps it
    book = contacts.book(name="position_changed", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # and the day of the ingestion
    day = datetime.date(2026, 11, 28)
    # load the sample
    book.ingest(paths=[data], day=day)
    # the file with the new position, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("position_changed")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write the new position
    with open(folder / "employees.csv", "w") as stream:
        # the headers
        print("person,company,position", file=stream)
        # and the position
        print("lena,quill,manager", file=stream)
    # load it
    book.ingest(paths=[folder], day=day)
    # connect
    server = store.server().attach()
    # the positions, by person and company
    positions = {
        (row.person, row.company): row.position for row in server.select(contacts.schema.Employee)
    }
    # the person holds the new position, and no other one in the company
    assert positions[("lena", "quill")] == "manager", positions
    # and there are as many positions as before
    assert len(positions) == 7, positions
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
