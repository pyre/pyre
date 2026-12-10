# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class CreateIndex(Operation):
    """
    Make an index a table declares, by its name
    """

    # interface
    def run(self, server):
        """
        Make my index of my table in the database of {server}
        """
        # make the index
        server.createIndex(table=self.table, name=self.name)
        # all done
        return

    # meta-methods
    def __init__(self, table, name, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table that declares the index
        self.table = table
        # and the name of the index
        self.name = name
        # all done
        return


# end of file
