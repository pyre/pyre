#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
A {user@host} configuration file in a later folder of the configuration path, such as the
working folder, overrides the one in the private folder of a package in an earlier folder,
whichever of the two names each file has
"""


def test() -> None:
    """
    Ship a {user@host} setting in the private folder of a package, override it with a raw file
    in a later folder, and check that the later folder wins
    """
    # support
    import os
    import shutil
    import pyre

    # get the executive
    executive = pyre.executive
    # and its name server
    nameserver = executive.nameserver
    # form the user tag the way the executive does
    user = f"{executive.user.username}@{executive.host.nickname}"

    # the products go in a scratch folder named after me
    scratch = "executive_configuration_order_user.scratch"
    # start clean
    shutil.rmtree(scratch, ignore_errors=True)
    # the folder of a package, which ships its user settings in its private folder
    shipped = os.path.join(scratch, "shipped")
    # and the working folder, with a raw file
    local = os.path.join(scratch, "local")
    # make the folder of user settings of the package
    os.makedirs(os.path.join(shipped, "ordering", "users"))
    # and the working folder
    os.makedirs(local)

    # the package ships a setting that gets overridden, and one that doesn't
    with open(os.path.join(shipped, "ordering", "users", f"{user}.yaml"), "w") as stream:
        # the section
        print("ordering:", file=stream)
        # the setting the working folder overrides
        print("    color: shipped", file=stream)
        # and the one it leaves alone
        print("    shape: shipped", file=stream)
    # the working folder overrides one of them
    with open(os.path.join(local, f"{user}.yaml"), "w") as stream:
        # the section
        print("ordering:", file=stream)
        # the override
        print("    color: local", file=stream)

    # search the two folders, the package first, the way the configuration path is searched
    executive.configure(
        namespace="ordering", cfgpath=[shipped, local], locator=pyre.tracking.here(level=0)
    )
    # the working folder wins the setting both files make
    assert nameserver["ordering.color"] == "local"
    # and the setting only the package makes comes through
    assert nameserver["ordering.shape"] == "shipped"

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
