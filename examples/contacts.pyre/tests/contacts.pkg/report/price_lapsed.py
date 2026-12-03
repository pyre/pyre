#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the report of a day shows the price in effect on that day
"""


def test():
    """
    Load the sample, and check the price of a product before and after it changed
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="price_lapsed.store", database="price_lapsed.sql")
    # and the book that keeps it
    book = contacts.book(name="price_lapsed", store=store)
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
    # the prices of the product whose price changed, on a day before
    (before,) = (
        product["prices"]
        for product in book.report(day=datetime.date(2024, 6, 1))["products"]
        if product["id"] == 1001
    )
    # and after
    (after,) = (
        product["prices"] for product in book.report(day=day)["products"] if product["id"] == 1001
    )
    # the earlier one was in effect then
    assert before == [(Decimal("4.50"), "each")], before
    # and the later one now
    assert after == [(Decimal("4.95"), "each")], after
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
