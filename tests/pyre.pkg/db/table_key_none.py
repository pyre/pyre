#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table without a primary key has an empty one
"""


def test():
    """
    Ask a table without a key for it
    """
    # access the package
    import pyre.db

    # a table of readings
    class Reading(pyre.db.table, id="readings"):
        # the city
        city = pyre.db.str()
        # and the count
        count = pyre.db.int()

    # the key is empty
    assert Reading.pyre_key() == (), Reading.pyre_key()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
