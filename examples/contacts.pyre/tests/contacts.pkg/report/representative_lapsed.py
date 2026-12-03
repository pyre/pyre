#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the report of a day names the representative in effect on that day
"""


def test():
    """
    Load the sample, and check the representative of a company before and after it changed
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(
        name="representative_lapsed.store", database="representative_lapsed.sql"
    )
    # and the book that keeps it
    book = contacts.book(name="representative_lapsed", store=store)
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
    # the representatives of the company whose representative changed, on a day before
    (before,) = (
        company["representatives"]
        for company in book.report(day=datetime.date(2023, 6, 1))["companies"]
        if company["id"] == "harbor"
    )
    # and after
    (after,) = (
        company["representatives"]
        for company in book.report(day=day)["companies"]
        if company["id"] == "harbor"
    )
    # the earlier one represented it then
    assert before == [("Ivo Petrakis", "account manager")], before
    # and the later one now
    assert after == [("Beatriz Quiroga", "account manager")], after
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
