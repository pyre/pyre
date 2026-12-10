# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class RenameColumn(Operation):
    """
    Rename a column of a table after the field that replaces it
    """

    # interface
    def run(self, server):
        """
        Rename my column in the database of {server} after my field
        """
        # rename the column
        server.renameColumn(table=self.table, name=self.name, field=self.field.field)
        # all done
        return

    # meta-methods
    def __init__(self, table, name, field, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # the name of the column
        self.name = name
        # and the reference to the field it is renamed after
        self.field = field
        # all done
        return


# end of file
