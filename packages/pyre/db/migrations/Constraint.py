# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Constraint:
    """
    A constraint of a table, as the server that holds the table describes it
    """

    # meta-methods
    def __init__(self, name, kind, columns, definition, **kwds):
        # chain up
        super().__init__(**kwds)
        # my name; {None} when the server keeps none
        self.name = name
        # what i am: "primary", "unique", "foreign" or "check"
        self.kind = kind
        # the names of the columns i constrain, in order
        self.columns = tuple(columns)
        # and the rule i enforce, as the server spells it
        self.definition = definition
        # all done
        return

    def __eq__(self, other):
        # two constraints are the same when everything the server says about them is
        return self._pyre_description() == other._pyre_description()

    def __hash__(self):
        # constraints that are the same hash the same
        return hash(self._pyre_description())

    def __repr__(self):
        # render what the server says about me
        return f"constraint{self._pyre_description()}"

    # implementation details
    def _pyre_description(self):
        """
        Everything the server says about me
        """
        # in order
        return (self.name, self.kind, self.columns, self.definition)


# end of file
