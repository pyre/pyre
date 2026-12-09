#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that references to the current directory add nothing to a path
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path

    # the current directory
    cwd = path()
    # has no parts
    assert tuple(cwd) == ()
    # and is spelled as usual
    assert str(cwd) == "."

    # check that the explicit spellings of the current directory are the same path
    for spec in (".", "./", "./.", ".//."):
        # so they all match
        assert path(spec) == cwd, f"{spec}: {tuple(path(spec))}"

    # check that references inside a path disappear: at its start
    assert path("./a") == path("a")
    # in its middle
    assert path("a/./b") == path("a", "b")
    # and anywhere in an absolute path
    assert path("/./a/.") == path("/a")
    # including the ones in separate fragments
    assert path("a", ".", "b") == path("a/b")

    # and that a path is relative to the current directory, however it is spelled
    assert path("a/b").relativeTo(".") == path("a/b")

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
