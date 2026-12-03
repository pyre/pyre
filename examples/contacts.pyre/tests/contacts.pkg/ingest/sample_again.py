#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that loading the sample a second time changes nothing
"""


def test():
    """
    Load the sample twice, and check that the second load adds and closes no entries
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="sample_again.store", database="sample_again.sql")
    # and the book that keeps it
    book = contacts.book(name="sample_again", store=store)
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
    # and again
    summaries = book.ingest(paths=[data], day=day)
    # go through what each file did the second time
    for path, summary in summaries.items():
        # it added no entries
        assert summary["added"] == [], (path, summary)
        # closed none
        assert summary["closed"] == [], (path, summary)
        # and skipped no rows
        assert summary["skipped"] == 0, (path, summary)
    # connect
    server = store.server().attach()
    # the emails of the people
    emails = list(server.select(contacts.schema.PersonalEmail))
    # are the ones of the first load
    assert len(emails) == 13, len(emails)
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
