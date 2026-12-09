#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that expanding the home directory leaves alone the paths that don't start with one
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path

    # go through paths of every shape
    for spec in ("asf.seeds", "a/b", "/", "/a/b"):
        # make a path
        p = path(spec)
        # expand it
        expanded = p.expanduser()
        # and check that nothing changed
        assert expanded == p, f"{spec}: {expanded}"

    # the current directory
    cwd = path()
    # stays as it is too
    assert cwd.expanduser() == cwd

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
