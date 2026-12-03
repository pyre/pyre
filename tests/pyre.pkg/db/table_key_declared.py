#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the primary key of a table is made of the fields it declares, in order
"""


def test():
    """
    Declare a key of two fields, and ask for it
    """
    # access the package
    import pyre.db

    # a table of visits
    class Visit(pyre.db.table, id="visits"):
        # the year
        year = pyre.db.int()
        # the month
        month = pyre.db.int()
        # and the count
        count = pyre.db.int()

    # whose key is the month
    Visit.pyre_primaryKey(Visit.month)
    # and the year
    Visit.pyre_primaryKey(Visit.year)
    # the key is the two fields, in the order of the calls
    assert [field.name for field in Visit.pyre_key()] == ["month", "year"], Visit.pyre_key()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
