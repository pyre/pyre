# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class AddUnique(Operation):
    """
    Require some fields of a table to be unique together
    """

    # interface
    def run(self, server):
        """
        Require my fields to be unique together in my table in the database of {server}
        """
        # add the constraint
        server.addUnique(table=self.table, fields=self.fields, name=self.name)
        # all done
        return

    # meta-methods
    def __init__(self, table, fields, name=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # the references to the fields, in order
        self.fields = tuple(fields)
        # and the name of the constraint; {None} leaves it to the server
        self.name = name
        # all done
        return


# end of file
