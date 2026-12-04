#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an empty cell of a csv source without quotes reads as {None}, in a column of text as in
every other column
"""


def test():
    """
    Read a row whose cells are empty but the first, and check what each field holds
    """
    # externals
    import io

    # access the package
    import pyre.records

    # a record
    class item(pyre.records.record):
        """
        The stock keeping unit, label, count, cost and expiration of an item
        """

        # the stock keeping unit
        sku = pyre.records.str()
        # the label
        label = pyre.records.str()
        # the count
        count = pyre.records.int()
        # the cost
        cost = pyre.records.float()
        # and the expiration
        expires = pyre.records.date()

    # a source with a row whose cells are empty but the first
    source = io.StringIO("sku,label,count,cost,expires\n4000,,,,\n")
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (record,) = csv.immutable(layout=item, stream=source)
    # every field but the first holds no value
    assert tuple(record) == ("4000", None, None, None, None), tuple(record)
    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # run the test
    test()


# end of file
