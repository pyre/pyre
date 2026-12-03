#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the primary key of a table is the column marked as such, when it declares none
"""


def test():
    """
    Mark a column as the key, and ask for it
    """
    # access the package
    import pyre.db

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the name
        name = pyre.db.str()
        # and the key
        id = pyre.db.int().primary()

    # the key is the marked column
    assert Granule.pyre_key() == (Granule.id.field,), Granule.pyre_key()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
