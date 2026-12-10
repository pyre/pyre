# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class CreateTable(Operation):
    """
    Make a table, with its indexes
    """

    # interface
    def run(self, server):
        """
        Make my table in the database of {server}, with its indexes
        """
        # make the table
        server.createTable(table=self.table)
        # all done
        return

    # meta-methods
    def __init__(self, table, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table, as it is made
        self.table = table
        # all done
        return


# end of file
