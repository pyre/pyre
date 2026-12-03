#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an entry whose file does not say when it takes effect takes effect on the day of
the ingestion
"""


def test():
    """
    Load the sample, then a telephone with no day, and read back when it took effect
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="effective_default.store", database="effective_default.sql")
    # and the book that keeps it
    book = contacts.book(name="effective_default", store=store)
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
    # the file with the new telephone, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("effective_default")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write a telephone, with no column for the day it takes effect
    with open(folder / "personal_phone.csv", "w") as stream:
        # the headers
        print("person,number", file=stream)
        # and the telephone
        print("hana,+420 555 0108", file=stream)
    # load it
    book.ingest(paths=[folder], day=day)
    # connect
    server = store.server().attach()
    # the telephones of the person
    phones = [
        (row.number, row.effective)
        for row in server.select(contacts.schema.PersonalPhone)
        if row.person == "hana"
    ]
    # the new one took effect on the day of the ingestion
    assert phones == [("+420 555 0108", day)], phones
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
