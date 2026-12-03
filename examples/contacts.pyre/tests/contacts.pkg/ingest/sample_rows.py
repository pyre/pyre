#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that loading the sample data puts the rows of each file in the table it is named after
"""


def test():
    """
    Load the sample, and count the rows of each table against the lines of its file
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="sample_rows.store", database="sample_rows.sql")
    # and the book that keeps it
    book = contacts.book(name="sample_rows", store=store)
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
    # go through the tables
    for table in book.tables:
        # count the rows of its file, after the line with the headers
        with open(data / f"{table.pyre_name}.csv") as stream:
            # one per line
            lines = len(stream.readlines()) - 1
        # count its rows
        rows = len(list(server.select(table)))
        # they must match
        assert rows == lines, (table.pyre_name, rows, lines)
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
