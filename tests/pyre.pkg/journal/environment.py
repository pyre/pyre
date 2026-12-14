#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import pyre
import journal


# the app
class Environment(pyre.application):
    """
    An application whose configuration leaves the journal settings to the environment
    """

    # the main entry point
    @pyre.export
    def main(self, *args, **kwds):
        """
        Verify that the journal settings are the ones the test harness placed in the environment
        """
        # check the decoration level
        assert journal.decor() == 3, journal.decor()
        # the maximum level of detail
        assert journal.detail() == 5, journal.detail()
        # and the note that tags the messages
        assert journal.tag() == "severity", journal.tag()
        # all done
        return 0


# bootstrap
if __name__ == "__main__":
    # instantiate
    app = Environment(name="environment")
    # invoke
    status = app.run()
    # share
    raise SystemExit(status)


# end of file
