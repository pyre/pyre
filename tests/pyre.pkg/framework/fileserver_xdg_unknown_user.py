#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the file server ignores an {XDG_CONFIG_HOME} that names the home of a user the system
doesn't know, and looks for the user configuration where it would if the variable were not set
"""

# externals
import os


def test():
    # point the variable at the home of a user that is not in the password database
    os.environ["XDG_CONFIG_HOME"] = "~pyre-no-such-user/config"
    # before the framework boots and its file server reads it
    import pyre

    # the factory
    path = pyre.primitives.path
    # the configuration folder of the XDG layout, when the variable is not set
    xdg = path("~/.config").resolve() / "pyre"
    # the user configuration lives there, if it exists, or in the legacy folder
    expected = xdg if xdg.exists() else path("~/.pyre").resolve()
    # check that this is where the file server looked
    assert pyre.executive.fileserver.xdg == expected, pyre.executive.fileserver.xdg

    # all done
    return


# main
if __name__ == "__main__":
    # do...
    test()


# end of file
