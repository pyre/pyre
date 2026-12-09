#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query whose connection to the catalog fails surfaces as a filesystem error
"""


def test():
    # support
    import pyre.filesystem

    # attempt to
    try:
        # get the packages the default engine relies on
        import earthaccess
        import requests
    # if they are not installed
    except ImportError:
        # there is nothing to check
        return None

    # the reason the connection fails
    reason = requests.exceptions.ConnectionError("Connection reset by peer")

    # a session whose requests never reach the catalog
    def reset(self, url, **kwds):
        """
        Fail the request for {url}, as a connection the catalog resets does
        """
        # the transport reports it this way
        raise reason

    # the way the sessions make their requests
    get = requests.sessions.Session.get
    # is replaced by one that fails
    requests.sessions.Session.get = reset
    # carefully
    try:
        # a filesystem whose query is well formed
        fs = pyre.filesystem.earthaccess(query={"short_name": "NISAR_L1_RSLC_V1"})
        # attempt to
        try:
            # discover, which asks the catalog
            fs.discover()
        # if it complained the way it should
        except fs.SearchError as error:
            # check that the query is on record
            assert error.uri == {"short_name": "NISAR_L1_RSLC_V1"}
            # and the reason the connection failed is there
            assert error.error is reason
        # if it didn't complain
        else:
            # that's a bug
            assert False, "unreachable"
    # either way
    finally:
        # put the way the sessions make their requests back
        requests.sessions.Session.get = get

    # all done
    return fs


# main
if __name__ == "__main__":
    # skip pyre initialization since we don't rely on the executive
    pyre_noboot = True
    # do...
    test()


# end of file
