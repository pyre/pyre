#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres hands back a sum, a smallest and a largest value in the type of their field,
and an average as a floating point number
"""


def test():
    """
    Summarize the costs and the dates of the offers of a product
    """
    # externals
    import datetime
    import decimal

    # access the package
    import pyre.db

    # a table of offers
    class Offer(pyre.db.table, id="pyre_aggregate_types"):
        # the product
        product = pyre.db.str()
        # its cost
        cost = pyre.db.decimal(precision=7, scale=2)
        # and the day of the offer
        day = pyre.db.date()

    # the summaries of the offers of each product
    class Summary(pyre.db.query, offer=Offer):
        # the product
        product = offer.product
        # the total of its costs
        total = pyre.db.sum(offer.cost)
        # the first day it was offered
        first = pyre.db.min(offer.day)
        # its largest cost
        largest = pyre.db.max(offer.cost)
        # and its average cost
        mean = pyre.db.average(offer.cost)
        # by product
        group = (product,)

    # connect
    db = pyre.db.postgres(name="aggregates").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Offer)
        # with two offers of one product
        db.insert(
            Offer.pyre_immutable(product="widget", cost="2.10", day=datetime.date(2026, 11, 2)),
            Offer.pyre_immutable(product="widget", cost="4.90", day=datetime.date(2026, 11, 1)),
        )
        # read the summary
        (row,) = db.select(Summary)
        # the total and the largest cost are fixed point numbers at the scale of the column
        assert (str(row.total), str(row.largest)) == ("7.00", "4.90"), (row.total, row.largest)
        # which they are by type, not only by value
        assert type(row.total) is decimal.Decimal and type(row.largest) is decimal.Decimal, row
        # the first day is a date
        assert row.first == datetime.date(2026, 11, 1), row.first
        # and the average is a floating point number
        assert type(row.mean) is float and abs(row.mean - 3.5) < 1e-9, row.mean
    # either way
    finally:
        # leave nothing behind
        db.execute("ROLLBACK")
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
