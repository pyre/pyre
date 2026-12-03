#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the package is accessible, and reaches the database support of the framework
"""


def test():
    """
    Import the package, and compare its database support with the one of the framework
    """
    # access the framework
    import pyre

    # and the package
    import contacts

    # its database support is the one of the framework
    assert contacts.db is pyre.db
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
