#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a folder refuses to describe a table, since it keeps nothing about the tables of its rows
"""


def test():
    """
    Ask a folder to describe a table
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # a table of readings
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # what a reading covers
        unit = pyre.db.str()

    # a folder
    folder = pyre.db.folder(name="folder_describe_refused")
    # attempt to
    try:
        # describe the table
        folder.describe(Harvest)
    # which must fail
    except exceptions.NotSupportedError as error:
        # saying why
        assert str(error) == "a folder keeps no description of the table harvests", str(error)
    # if it doesn't
    else:
        # the folder described it
        assert False, "a folder described a table"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
