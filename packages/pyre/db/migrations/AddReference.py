# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class AddReference(Operation):
    """
    Make some fields of a table refer to the fields of another, in the same order
    """

    # interface
    def run(self, server):
        """
        Make my fields refer to my targets in the database of {server}
        """
        # add the constraint
        server.addReference(
            table=self.table,
            fields=self.fields,
            referred=self.targets[0].table,
            targets=self.targets,
            name=self.name,
            onDelete=self.onDelete,
            onUpdate=self.onUpdate,
        )
        # all done
        return

    # meta-methods
    def __init__(self, table, fields, targets, name=None, onDelete=None, onUpdate=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # the table
        self.table = table
        # the references to the fields that refer, in order
        self.fields = tuple(fields)
        # and to the ones they refer to, in the same order
        self.targets = tuple(targets)
        # the name of the constraint; {None} leaves it to the server
        self.name = name
        # what happens to my rows when the ones they refer to go away
        self.onDelete = onDelete
        # or change their keys
        self.onUpdate = onUpdate
        # all done
        return


# end of file
