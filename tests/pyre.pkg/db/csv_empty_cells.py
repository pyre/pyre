#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that an empty cell of a csv source without quotes reads as {None}, in a column of text as
in every other column
"""


def test():
    """
    Read a row whose cells are all empty but its key
    """
    # externals
    import io

    # access the package
    import pyre.db
    import pyre.records

    # a table of people
    class Person(pyre.db.table, id="people"):
        # the key
        id = pyre.db.int().primary()
        # the name
        name = pyre.db.str()
        # the age
        age = pyre.db.int()
        # the height
        height = pyre.db.float()
        # and the birthday
        birthday = pyre.db.date()

    # a source with a row of empty cells but the key
    source = io.StringIO("id,name,age,height,birthday\n1,,,,\n")
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (row,) = csv.immutable(layout=Person, stream=source)
    # every field but the key holds no value
    assert tuple(row) == (1, None, None, None, None), tuple(row)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
