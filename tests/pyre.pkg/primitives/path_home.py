#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that paths that start at a home directory are expanded when they are made
"""


def test():
    # externals
    import os
    import pwd

    # the home of the factory
    import pyre.primitives

    # the factory
    path = pyre.primitives.path

    # the home directory of the current user
    home = path.home()
    # is absolute
    assert home.isAbsolute()
    # and is where a path that starts at '~' leads
    assert path("~") == home
    # along with everything below it
    assert path("~/a/b") == home / "a" / "b"

    # the record of the current user in the password database
    record = pwd.getpwuid(os.getuid())
    # names the home directory that the user name leads to
    assert path.home(user=record.pw_name) == path(record.pw_dir)
    # and so does a path that starts at it
    assert path(f"~{record.pw_name}/a") == path(record.pw_dir, "a")

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
