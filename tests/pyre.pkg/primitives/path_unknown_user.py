#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a path that starts at the home of a user the system doesn't know stays as it was
written, and that expanding it leaves it as it was
"""


def test():
    # the home of the factory
    import pyre.primitives

    # a user that is not in the password database
    user = "pyre-no-such-user"
    # a path that starts at the home directory of that user
    p = pyre.primitives.path(f"~{user}/data")

    # check that it stays relative
    assert p.isAbsolute() is False
    # and keeps its parts as written
    assert tuple(p) == (f"~{user}", "data")

    # and that expanding it leaves it as it was
    assert p.expanduser() == p

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
