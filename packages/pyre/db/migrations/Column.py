# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Column:
    """
    A column of a table, as the server that holds the table describes it
    """

    # meta-methods
    def __init__(self, name, type, required, default=None, generated=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # my name
        self.name = name
        # my type, as the server spells it
        self.type = type
        # whether every row must have a value for me
        self.required = required
        # the expression of my default, as the server spells it; {None} when i have none
        self.default = default
        # how the server assigns my values: "always", "by default", or {None} when it doesn't
        self.generated = generated
        # all done
        return

    def __eq__(self, other):
        # two columns are the same when everything the server says about them is
        return self._pyre_description() == other._pyre_description()

    def __hash__(self):
        # columns that are the same hash the same
        return hash(self._pyre_description())

    def __repr__(self):
        # render what the server says about me
        return f"column{self._pyre_description()}"

    # implementation details
    def _pyre_description(self):
        """
        Everything the server says about me
        """
        # in order
        return (self.name, self.type, self.required, self.default, self.generated)


# end of file
