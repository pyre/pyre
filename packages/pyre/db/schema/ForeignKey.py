# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# declaration
class ForeignKey:
    """
    A field decorator that encapsulates references to table fields
    """

    # types
    from .FieldReference import FieldReference as fieldReference

    # public data
    update = None  # the specified action to take when the referenced field is updated
    delete = None  # the specified action to take when the referenced field is deleted
    reference = None  # the table/field i refer to

    # interface
    @property
    def field(self):
        """
        Return the field to which I refer
        """
        # my reference knows
        return self.reference.field

    @property
    def table(self):
        """
        Return the table to which I refer
        """
        # my reference knows
        return self.reference.table

    def targets(self):
        """
        Build the references to the fields i refer to: the one i name, or those of the primary
        key of my table, as it stands when i am asked
        """
        # a reference that names its field
        if self.reference.field is not None:
            # refers to it alone
            return (self.reference,)
        # the others refer to the primary key of their table
        table = self.reference.table
        # field by field, in order
        return tuple(self.fieldReference(table=table, field=field) for field in table.pyre_key())

    # meta methods
    def __init__(self, key=None, onDelete=None, onUpdate=None, **kwds):
        # chain up
        super().__init__(**kwds)

        # if {key} is already a field reference
        if isinstance(key, self.fieldReference):
            # save it
            reference = key
        # otherwise, assume {key} is a table
        else:
            # and build a default reference to it
            reference = self.fieldReference(table=key, field=None)

        # record the field reference
        self.reference = reference
        # and the actions
        self.delete = onDelete
        self.update = onUpdate

        # all done
        return


# end of file
