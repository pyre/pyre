#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an entry whose file says when it lapsed is kept, along with the one in effect
"""


def test():
    """
    Load the sample, and read back the two emails of the person whose email changed
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="history_kept.store", database="history_kept.sql")
    # and the book that keeps it
    book = contacts.book(name="history_kept", store=store)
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
    # connect
    server = store.server().attach()
    # the emails of the person whose email changed, by the day they took effect
    emails = sorted(
        (row.effective, row.until, row.email)
        for row in server.select(contacts.schema.PersonalEmail)
        if row.person == "goran"
    )
    # the old one lapsed when the new one took effect
    assert emails == [
        (datetime.date(2016, 4, 1), datetime.date(2024, 6, 30), "goran@example.com"),
        (datetime.date(2024, 6, 30), None, "goran.lukic@example.org"),
    ], emails
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
