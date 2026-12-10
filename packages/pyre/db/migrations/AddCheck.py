# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class AddCheck(Operation):
    """
    Require the rows of a table to pass a check
    """

    # interface
    def run(self, server):
        """
        Require the rows of my table in the database of {server} to pass my check
        """
        # add the constraint
        server.addCheck(table=self.table, check=self.check, name=self.name)
        # all done
        return

    # meta-methods
    def __init__(self, table, check, name=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # the expression its rows must pass
        self.check = check
        # and the name of the constraint; {None} leaves it to the server
        self.name = name
        # all done
        return


# end of file
