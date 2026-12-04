#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Read records from a csv source that lacks the column of a field that refuses {None}: the reader
has no opinion on what the field needs, so the field takes its default
"""


def test():
    """
    Read a csv source without a column for a field that refuses {None}, and check that the field
    takes its default
    """
    # externals
    import io

    # access the package
    import pyre.records

    # a record
    class item(pyre.records.record):
        """
        The stock keeping unit and cost of an item
        """

        # the stock keeping unit
        sku = pyre.records.str()
        # and the cost
        cost = pyre.records.float()
        # which every item must have
        cost.optional = False
        # and which is free unless a source says otherwise
        cost.default = 0.0

    # a source without a column for the cost
    source = io.StringIO("sku,price\n4000,2.0\n")
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (record,) = csv.immutable(layout=item, stream=source)
    # the cost takes its default
    assert tuple(record) == ("4000", 0.0), tuple(record)

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # run the test
    test()


# end of file
