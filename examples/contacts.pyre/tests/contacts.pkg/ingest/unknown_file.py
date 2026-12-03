#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a file named after none of the tables is reported and left out
"""


def test():
    """
    Load a file whose name is not the name of a table, and check that nothing was loaded
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="unknown_file.store", database="unknown_file.sql")
    # and the book that keeps it
    book = contacts.book(name="unknown_file", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # and the day of the ingestion
    day = datetime.date(2026, 11, 28)
    # and the journal
    import journal

    # the reports of the rows that are skipped
    channel = journal.error("contacts.ingest")
    # go to a file named after this driver, kept for inspection
    channel.device = journal.file(path="unknown_file.log")
    # and do not stop the load
    channel.fatal = False
    # the file, kept in a folder of its own
    folder = contacts.primitives.path("unknown_file")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write a file named after no table
    with open(folder / "friends.csv", "w") as stream:
        # the headers
        print("id,name", file=stream)
        # and a row
        print("zed,Zed Nobody", file=stream)
    # load it
    summaries = book.ingest(paths=[folder / "friends.csv"], day=day)
    # nothing was loaded
    assert summaries == {}, summaries
    # let go of the file of the reports
    channel.device = journal.trash()
    # read it
    with open("unknown_file.log") as stream:
        # all of it
        report = stream.read()
    # it names the file
    assert "friends.csv' is named after none of the tables" in report, report
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
