#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that moving a contact list from one sqlite file into another copies every row
"""


def test():
    """
    Load the sample into one contact list, move it into another, and compare their reports
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="move_sqlite.store", database="move_sqlite.sql")
    # and the book that keeps it
    book = contacts.book(name="move_sqlite", store=store)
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
    # another contact list, in a sqlite file of its own
    target = contacts.book(
        name="move_sqlite.target",
        store=contacts.stores.sqlite(
            name="move_sqlite.target.store", database="move_sqlite.target.sql"
        ),
    )
    # starts from scratch
    target.remove()
    # move the sample into it
    target.move(source=store)
    # the two report the same contacts
    assert target.report(day=day) == book.report(day=day)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
