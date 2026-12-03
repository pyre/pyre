#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a row the database refuses is reported, naming its file and line, and skipped,
while the rest of its file loads
"""


def test():
    """
    Load the sample, then a file with an email that belongs to nobody, and check what was loaded
    and what was reported
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="refused_row.store", database="refused_row.sql")
    # and the book that keeps it
    book = contacts.book(name="refused_row", store=store)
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
    channel.device = journal.file(path="refused_row.log")
    # and do not stop the load
    channel.fatal = False
    # load the sample
    book.ingest(paths=[data], day=day)
    # the file with the bad row, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("refused_row")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write two emails, the first without the person it belongs to
    with open(folder / "personal_email.csv", "w") as stream:
        # the headers
        print("person,email,effective", file=stream)
        # the bad row
        print(",nobody@example.com,2026-11-01", file=stream)
        # and a good one
        print("ivo,ivo.petrakis@example.org,2026-11-01", file=stream)
    # load it
    summaries = book.ingest(paths=[folder], day=day)
    # its summary
    (summary,) = summaries.values()
    # one row was skipped, and the other added
    assert summary["skipped"] == 1 and len(summary["added"]) == 1, summary
    # let go of the file of the reports
    channel.device = journal.trash()
    # read it
    with open("refused_row.log") as stream:
        # all of it
        report = stream.read()
    # it names the file and the line
    assert "personal_email.csv, line 2" in report, report
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
