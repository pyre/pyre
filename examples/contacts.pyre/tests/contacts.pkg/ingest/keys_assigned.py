#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the entries added by a load come back with the keys the server assigned them
"""


def test():
    """
    Load the sample, and check the keys of the emails it added
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="keys_assigned.store", database="keys_assigned.sql")
    # and the book that keeps it
    book = contacts.book(name="keys_assigned", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # and the day of the ingestion
    day = datetime.date(2026, 11, 28)
    # load the sample
    summaries = book.ingest(paths=[data], day=day)
    # the summary of the emails of the people
    (summary,) = (summary for path, summary in summaries.items() if path.stem == "personal_email")
    # the keys of the emails it added
    keys = [entry.id for entry in summary["added"]]
    # every email has one, an integer
    assert len(keys) == 13 and all(type(key) is int for key in keys), keys
    # and no two are the same
    assert len(set(keys)) == len(keys), keys
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
