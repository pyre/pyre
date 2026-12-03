#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a csv source must have the column of a field of the primary key the table
declares
"""


def test():
    """
    Read a source without the column of a field of the declared key
    """
    # externals
    import io

    # access the package
    import pyre.db
    import pyre.records

    # a table of people
    class Person(pyre.db.table, id="people"):
        # the key
        id = pyre.db.int()
        # and the name
        name = pyre.db.str()

    # whose key is declared by the table
    Person.pyre_primaryKey(Person.id)

    # a source without a column for the id
    source = io.StringIO("name\nalec\n")
    # make a reader
    csv = pyre.records.csv()
    # attempt to
    try:
        # read the source
        rows = tuple(csv.immutable(layout=Person, stream=source))
    # which is refused before its first row
    except pyre.records.exceptions.MissingColumnError as error:
        # by naming the field
        assert error.field == "id", error.field
    # anything else
    else:
        # is a failure
        assert False, rows
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
