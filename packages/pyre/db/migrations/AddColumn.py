# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class AddColumn(Operation):
    """
    Add a column to a table; a column that insists on a value takes {fill} in the rows there
    already, when it is given one
    """

    # interface
    def run(self, server):
        """
        Add my column to my table in the database of {server}; a column with a value for the
        rows there already is added without insisting on a value, given it, and then made to
        insist
        """
        # the column
        field = self.field.field
        # a column without a value for the rows there already
        if self.fill is None:
            # is added as it is declared
            server.addColumn(table=self.table, field=field)
            # and that's all
            return
        # the others are added without insisting on a value
        server.addColumn(table=self.table, field=field, required=False)
        # give the rows there already their value
        server.fillColumn(table=self.table, field=field, value=self.fill)
        # and insist on one, when the column is declared to
        if field._notNull:
            # from now on
            server.requireColumn(table=self.table, field=field)
        # all done
        return

    # meta-methods
    def __init__(self, table, field, fill=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # the reference to the column, as it is added
        self.field = field
        # and the value of the column in the rows there already; {None} when they get none
        self.fill = fill
        # all done
        return


# end of file
