#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a sheet written in csv format reads back as it was: empty text stays empty text, and
a missing value stays missing, in text and number columns alike
"""


def test():
    """
    Write a sheet with empty text and missing values to a stream, read it back, and compare
    """
    # externals
    import io

    # access the package
    import pyre.tabular

    # lay out a sheet
    class pricing(pyre.tabular.sheet):
        """
        The label, note and price of each item
        """

        # the stock keeping unit
        sku = pyre.tabular.str()
        # the label
        label = pyre.tabular.str()
        # the note
        note = pyre.tabular.str()
        # and the price
        price = pyre.tabular.float()

    # the records: a full one, one with an empty label and no note, and one without a price
    data = [
        ("4000", "tomatoes", "ripe", 2.95),
        ("4001", "", None, 0.35),
        ("4002", "grapes", "", None),
    ]
    # make a sheet
    sheet = pricing(name="vegetables")
    # and fill it
    sheet.pyre_immutable(data=data)

    # make a stream
    stream = io.StringIO()
    # and a writer
    csv = pyre.tabular.csv()
    # write the sheet to the stream
    csv.write(sheet=sheet, stream=stream)
    # go back to its beginning
    stream.seek(0)
    # make another sheet
    copy = pricing(name="copy")
    # and fill it with what the stream holds
    copy.pyre_immutable(data=csv.read(layout=pricing, stream=stream))
    # its records
    loaded = [tuple(record) for record in copy]
    # are the ones that were written
    assert loaded == data, loaded

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # run the test
    test()


# end of file
