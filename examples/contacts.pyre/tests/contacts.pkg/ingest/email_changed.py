#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that loading a changed email closes the one it replaces on the day the new one takes
effect, and keeps both
"""


def test():
    """
    Load the sample, then a new email of one person, and check both of the person's emails
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="email_changed.store", database="email_changed.sql")
    # and the book that keeps it
    book = contacts.book(name="email_changed", store=store)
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
    # the file with the new email, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("email_changed")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write the new email of one person
    with open(folder / "personal_email.csv", "w") as stream:
        # the headers
        print("person,email,effective", file=stream)
        # and the email
        print("aldo,aldo.brenner@example.org,2026-11-01", file=stream)
    # load it
    book.ingest(paths=[folder], day=day)
    # connect
    server = store.server().attach()
    # the emails of the person, by the day they took effect
    emails = sorted(
        (row.effective, row.until, row.email)
        for row in server.select(contacts.schema.PersonalEmail)
        if row.person == "aldo"
    )
    # the old one lapsed when the new one took effect, and the new one is in effect
    assert emails == [
        (datetime.date(2021, 3, 1), datetime.date(2026, 11, 1), "aldo@example.com"),
        (datetime.date(2026, 11, 1), None, "aldo.brenner@example.org"),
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
