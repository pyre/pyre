#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a csv source may lack the column of a field that refuses {NULL} but has a default,
whichever is declared first: the field holds {DEFAULT}, so the database supplies the default
"""


def test():
    """
    Read a source without the columns of two fields with defaults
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
        # the city, which refuses {NULL} and has a default
        city = pyre.db.str().notNull().setDefault("Pasadena")
        # and the country, declared the other way around
        country = pyre.db.str().setDefault("USA").notNull()

    # a source without a column for either
    source = io.StringIO("id\n1\n")
    # make a reader
    csv = pyre.records.csv()
    # read the source
    (row,) = csv.immutable(layout=Person, stream=source)
    # the city is not given
    assert row.city is pyre.db.default, row.city
    # and neither is the country
    assert row.country is pyre.db.default, row.country
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
