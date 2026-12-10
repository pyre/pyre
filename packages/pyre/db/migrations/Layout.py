# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Layout:
    """
    A table as the server that holds it describes it: its columns, its constraints, and the
    indexes that enforce none of them
    """

    # interface
    def column(self, name):
        """
        Find my column {name}; {None} when i have none by that name
        """
        # go through my columns
        for column in self.columns:
            # and when one goes by {name}
            if column.name == name:
                # hand it over
                return column
        # otherwise, there is none
        return None

    # meta-methods
    def __init__(self, name, columns, constraints, indexes, **kwds):
        # chain up
        super().__init__(**kwds)
        # the name of the table
        self.name = name
        # its columns, in the order the server keeps them
        self.columns = tuple(columns)
        # its constraints, by name
        self.constraints = tuple(constraints)
        # and the indexes that enforce none of them, by name
        self.indexes = tuple(indexes)
        # all done
        return


# end of file
