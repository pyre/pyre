#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a quoted empty cell of a csv source reads as empty text, and an empty cell without
quotes next to it as {None}
"""


def test():
    """
    Read a row with a quoted empty cell and an empty cell without quotes, and check what each
    field holds
    """
    # externals
    import io

    # access the package
    import pyre.records

    # a record
    class item(pyre.records.record):
        """
        The stock keeping unit, label and note of an item
        """

        # the stock keeping unit
        sku = pyre.records.str()
        # the label
        label = pyre.records.str()
        # and the note
        note = pyre.records.str()

    # a source with a row whose label is quoted empty text, and whose note is missing
    source = io.StringIO('sku,label,note\n4000,"",\n')
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (record,) = csv.immutable(layout=item, stream=source)
    # the label is empty text, and the note holds no value
    assert tuple(record) == ("4000", "", None), tuple(record)
    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # run the test
    test()


# end of file
