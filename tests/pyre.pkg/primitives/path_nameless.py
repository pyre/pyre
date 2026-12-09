#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the root and the current directory refuse to have their names replaced
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path

    # go through the paths without a name of their own
    for spec in ("/", "."):
        # make a path
        p = path(spec)
        # attempt to
        try:
            # replace its name
            p.withName("x")
            # which should fail
            assert False, "unreachable"
        # and when it does
        except ValueError as error:
            # check that it identified the problem correctly
            assert str(error) == f"'{spec}' has no name to replace"
        # attempt to
        try:
            # give it a suffix
            p.withSuffix(".y")
            # which should fail
            assert False, "unreachable"
        # and when it does
        except ValueError as error:
            # check that it identified the problem correctly
            assert str(error) == f"'{spec}' has no name to replace"

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
