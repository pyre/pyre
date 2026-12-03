#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check the companies in the report, with their employees and the representatives in effect
"""


def test():
    """
    Load the sample, and check the companies in the report of the day of the ingestion
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="companies.store", database="companies.sql")
    # and the book that keeps it
    book = contacts.book(name="companies", store=store)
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
    # gather the report
    report = book.report(day=day)
    # check the companies
    assert report["companies"] == [
        {
            "id": "harbor",
            "name": "Harbor Instruments",
            "employees": [("Aldo Brenner", "engineer"), ("Dana Whitlock", "buyer")],
            "representatives": [("Beatriz Quiroga", "account manager")],
        },
        {
            "id": "quill",
            "name": "Quill and Ledger Stationers",
            "employees": [("Cyril Ashdown", "manager"), ("Lena Fairweather", "clerk")],
            "representatives": [("Emil Varga", "sales agent")],
        },
        {
            "id": "tessera",
            "name": "Tessera Optics",
            "employees": [("Farah Nazari", "designer"), ("Kenji Morioka", "engineer")],
            "representatives": [("Hana Moravec", "regional representative")],
        },
        {
            "id": "wren",
            "name": "Wren Logistics",
            "employees": [("June Callender", "dispatcher")],
            "representatives": [("Goran Lukic", "account manager")],
        },
    ], report["companies"]
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
