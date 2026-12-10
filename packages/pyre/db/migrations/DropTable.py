# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class DropTable(Operation):
    """
    Remove a table, with its rows
    """

    # interface
    def run(self, server):
        """
        Remove my table from the database of {server}, with its rows
        """
        # remove the table
        server.dropTable(table=self.table)
        # all done
        return

    # meta-methods
    def __init__(self, table, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # all done
        return


# end of file
