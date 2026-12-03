# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# the nodes of the algebra of the fields
from ... import descriptors

# the expressions whose values only the server decides
from .ServerSide import ServerSide


# declaration
class Aggregate(ServerSide, descriptors.stem.operator):
    """
    The summary of the values of {field} over the rows of a group, which {function} names: their
    count, sum, smallest, largest or average; a count without a field counts the rows, and one
    with {distinct} counts each value once

    An aggregate is a node of the algebra of the fields, whose operand is the field it summarizes,
    so it takes part in projections and in the restriction of the groups of a query; the server
    computes it, since the rows of a group are known only there
    """

    # public data
    @property
    def meaning(self):
        """
        What i compute, as the report of an evaluation names it
        """
        # the summary of the rows of a group
        return f"the {self.function} of the rows of a group"

    @property
    def field(self):
        """
        The field i summarize, or {None} when i count the rows
        """
        # it is my operand, when i have one
        return self.operands[0] if self.operands else None

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am an aggregate
        """
        # ask for my handler
        return authority._pyre_onAggregate(node=self, **kwds)

    # meta-methods
    def __init__(self, function, field=None, distinct=False, **kwds):
        # chain up, with the field as my operand, when there is one, and the refusal to compute
        # me in python as my evaluator
        super().__init__(
            evaluator=self.evaluate, operands=() if field is None else (field,), **kwds
        )
        # the summary i compute
        self.function = function
        # and whether i take each value once
        self.distinct = distinct
        # all done
        return


# end of file
