#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check the products in the report, with the price and the costs in effect
"""


def test():
    """
    Load the sample, and check the products in the report of the day of the ingestion
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="products.store", database="products.sql")
    # and the book that keeps it
    book = contacts.book(name="products", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # and the day of the ingestion
    day = datetime.date(2026, 11, 28)
    # support
    from decimal import Decimal

    # load the sample
    book.ingest(paths=[data], day=day)
    # gather the report
    report = book.report(day=day)
    # check the products
    assert report["products"] == [
        {
            "id": 1001,
            "name": "Field Notebook",
            "prices": [(Decimal("4.95"), "each")],
            "costs": [("Quill and Ledger Stationers", Decimal("2.10"), "each")],
        },
        {
            "id": 1002,
            "name": "Survey Tripod",
            "prices": [(Decimal("189.00"), "each")],
            "costs": [("Harbor Instruments", Decimal("120.00"), "each")],
        },
        {
            "id": 1003,
            "name": "Lens Cleaning Kit",
            "prices": [(Decimal("12.75"), "kit")],
            "costs": [("Tessera Optics", Decimal("6.40"), "kit")],
        },
        {
            "id": 1004,
            "name": "Cable Ties",
            "prices": [(Decimal("6.20"), "pack")],
            "costs": [
                ("Quill and Ledger Stationers", Decimal("3.05"), "pack"),
                ("Wren Logistics", Decimal("2.75"), "pack"),
            ],
        },
    ], report["products"]
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
