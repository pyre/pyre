# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Index:
    """
    An index of a table that enforces none of its constraints, as the server that holds the
    table describes it
    """

    # meta-methods
    def __init__(self, name, unique, columns, definition, **kwds):
        # chain up
        super().__init__(**kwds)
        # my name
        self.name = name
        # whether no two rows may share my values
        self.unique = unique
        # the names of the columns i cover, in order
        self.columns = tuple(columns)
        # and the statement that would make me, as the server spells it
        self.definition = definition
        # all done
        return

    def __eq__(self, other):
        # two indexes are the same when everything the server says about them is
        return self._pyre_description() == other._pyre_description()

    def __hash__(self):
        # indexes that are the same hash the same
        return hash(self._pyre_description())

    def __repr__(self):
        # render what the server says about me
        return f"index{self._pyre_description()}"

    # implementation details
    def _pyre_description(self):
        """
        Everything the server says about me
        """
        # in order
        return (self.name, self.unique, self.columns, self.definition)


# end of file
