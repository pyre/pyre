#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that only the first thing a path is built from can start it at a home directory: a name
that starts with the home marker joins a path as itself
"""


def test():
    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path
    # a folder
    folder = path("/data/sheets")

    # a path that starts with the marker starts at the home directory
    assert path("~") == path.home()
    # and so does one built from pieces, when the marker comes first
    assert path("~", "notes") == path.home() / "notes"
    # but a file named after a user joins the folder that holds it
    assert str(folder / "~root") == "/data/sheets/~root"
    # as does a lock file of an office suite
    assert str(folder / "~$budget.xlsx") == "/data/sheets/~$budget.xlsx"
    # and the marker by itself
    assert str(folder / "~") == "/data/sheets/~"
    # the current directory is a folder like any other
    assert str(path() / "~root") == "~root"
    # and a marker that follows other pieces is a name too
    assert tuple(path("a", "~/b")) == ("a", "~", "b")

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
