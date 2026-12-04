#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a csv source may lack the column of a field that refuses {NULL} and has no default:
the field holds {DEFAULT}, and what that means is up to the database
"""


def test():
    """
    Read a source without the column of a name that refuses {NULL}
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
        # and the name, which every person has
        name = pyre.db.str().notNull()

    # a source without a column for the name
    source = io.StringIO("id\n1\n")
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (row,) = csv.immutable(layout=Person, stream=source)
    # the name is not given
    assert row.name is pyre.db.default, row.name
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
