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
class Tagged(pyre.application):
    """
    An application whose configuration names the note that tags its messages
    """

    # the main entry point
    @pyre.export
    def main(self, *args, **kwds):
        """
        Verify that the journal tags messages with the expected note
        """
        # check the note the journal uses
        assert journal.tag() == "severity", journal.tag()
        # all done
        return 0


# bootstrap
if __name__ == "__main__":
    # instantiate
    app = Tagged(name="tagged")
    # invoke
    status = app.run()
    # share
    raise SystemExit(status)


# end of file
