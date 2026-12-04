#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a quoted empty cell of a csv source reads as empty text in a table, and an empty
cell without quotes next to it as {None}
"""


def test():
    """
    Read a row with a quoted empty cell and an empty cell without quotes, and check what each
    field holds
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
        # and the nickname
        nickname = pyre.db.str()

    # a source with a row whose name is quoted empty text, and whose nickname is missing
    source = io.StringIO('id,name,nickname\n1,"",\n')
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (row,) = csv.immutable(layout=Person, stream=source)
    # the name is empty text, and the nickname holds no value
    assert tuple(row) == (1, "", None), tuple(row)
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
