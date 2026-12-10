# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class Statement(Operation):
    """
    Run a statement written by hand
    """

    # interface
    def run(self, server):
        """
        Run my statement in the database of {server}
        """
        # run the statement
        server.execute(self.sql)
        # all done
        return

    # meta-methods
    def __init__(self, sql, **kwds):
        # chain up
        super().__init__(**kwds)
        # the statement
        self.sql = sql
        # all done
        return


# end of file
