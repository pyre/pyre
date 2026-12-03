#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an entry that would make the one it replaces lapse before it took effect is
refused by the database
"""


def test():
    """
    Load the sample, then an email that takes effect before the one in effect did, and check
    that both stay as they were
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="period_refused.store", database="period_refused.sql")
    # and the book that keeps it
    book = contacts.book(name="period_refused", store=store)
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
    channel.device = journal.file(path="period_refused.log")
    # and do not stop the load
    channel.fatal = False
    # load the sample
    book.ingest(paths=[data], day=day)
    # the file with the early email, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("period_refused")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write an email that takes effect before the one in effect did
    with open(folder / "personal_email.csv", "w") as stream:
        # the headers
        print("person,email,effective", file=stream)
        # and the email
        print("kenji,kenji.morioka@example.net,2019-01-01", file=stream)
    # load it
    summaries = book.ingest(paths=[folder], day=day)
    # its summary
    (summary,) = summaries.values()
    # the row was skipped
    assert summary["skipped"] == 1 and summary["added"] == [], summary
    # let go of the file of the reports
    channel.device = journal.trash()
    # connect
    server = store.server().attach()
    # the emails of the person
    emails = [
        (row.email, row.until)
        for row in server.select(contacts.schema.PersonalEmail)
        if row.person == "kenji"
    ]
    # are the one of the sample, still in effect
    assert emails == [("kenji@example.org", None)], emails
    # let go
    server.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
