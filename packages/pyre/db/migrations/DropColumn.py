# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class DropColumn(Operation):
    """
    Remove a column, by name, from a table
    """

    # interface
    def run(self, server):
        """
        Remove my column from my table in the database of {server}, with its values
        """
        # remove the column
        server.dropColumn(table=self.table, name=self.name)
        # all done
        return

    # meta-methods
    def __init__(self, table, name, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # and the name of the column
        self.name = name
        # all done
        return


# end of file
