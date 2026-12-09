#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a path knows whether it exists: a file and the folders that hold it do, while a
missing file and a path that runs through a file do not
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path
    # this driver
    me = path(__file__).resolve()

    # exists
    assert me.exists() is True
    # and so do the folders that hold it
    assert me.parent.exists() is True
    # the root of the filesystem
    assert path("/").exists() is True
    # and the current directory
    assert path().exists() is True
    # a file that isn't there doesn't
    assert (me.parent / "pyre-no-such-file").exists() is False
    # and neither does a path that runs through a file
    assert (me / "inside").exists() is False

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
