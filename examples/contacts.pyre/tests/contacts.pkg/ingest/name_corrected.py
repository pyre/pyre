#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that loading a corrected name of a person writes it over the one that was there
"""


def test():
    """
    Load the sample, then a corrected name of one person, and read the name back
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="name_corrected.store", database="name_corrected.sql")
    # and the book that keeps it
    book = contacts.book(name="name_corrected", store=store)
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
    # the file with the correction, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("name_corrected")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write the corrected name
    with open(folder / "people.csv", "w") as stream:
        # the headers
        print("id,name", file=stream)
        # and the person
        print("bea,Beatriz Quiroga Lenz", file=stream)
    # load it
    book.ingest(paths=[folder], day=day)
    # connect
    server = store.server().attach()
    # the names of the people, by key
    names = {row.id: row.name for row in server.select(contacts.schema.Person)}
    # the correction is in
    assert names["bea"] == "Beatriz Quiroga Lenz", names["bea"]
    # and the others are as they were
    assert len(names) == 12 and names["aldo"] == "Aldo Brenner", names
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
