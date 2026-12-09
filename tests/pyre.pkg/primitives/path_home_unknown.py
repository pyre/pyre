#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that asking for the home directory of a user the system doesn't know raises an error that
names the user
"""


def test():
    # the home of the factory
    import pyre.primitives

    # a user that is not in the password database
    user = "pyre-no-such-user"
    # the factory
    path = pyre.primitives.path

    # attempt to
    try:
        # find the home directory of that user
        path.home(user=user)
        # which should fail
        assert False, "unreachable"
    # and when it does
    except path.UnknownUserError as error:
        # check that it names the user
        assert error.user == user
        # and the home directory it could not find
        assert error.path == f"~{user}"

    # all done
    return


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
