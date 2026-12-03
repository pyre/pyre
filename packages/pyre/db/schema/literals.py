# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# get the nodes
from ...calc.Node import Node as node


# the rich literals
class Literal(node.literal):
    """
    A keyword of SQL that stands for a value, such as {NULL} and {DEFAULT}

    A keyword is no operand of its own: an operation of the algebra with a field of a table is
    left to the field, so it becomes an expression of the fields, whose mill decides what the
    keyword may mean there
    """

    # the operations of the algebra
    def _pyre_leave(self, other):
        """
        Leave the operation with {other} to {other}
        """
        # by saying i do not know how to do it
        return NotImplemented

    # the comparisons
    __eq__ = __ne__ = __lt__ = __le__ = __gt__ = __ge__ = _pyre_leave
    # the arithmetic
    __add__ = __sub__ = __mul__ = __truediv__ = __floordiv__ = __mod__ = __pow__ = _pyre_leave
    # its reflections
    __radd__ = __rsub__ = __rmul__ = __rtruediv__ = __rfloordiv__ = __rmod__ = _pyre_leave
    # including the power
    __rpow__ = _pyre_leave
    # the conjunction and the disjunction
    __and__ = __or__ = __rand__ = __ror__ = _pyre_leave
    # and, since a keyword is still a key of dictionaries and a member of sets, its identity
    __hash__ = object.__hash__

    # my representations
    def __str__(self):
        """
        Render me as my keyword
        """
        # easy enough
        return self.value

    def __repr__(self):
        """
        Render me as my keyword
        """
        # easy enough
        return self.value


# the constants: the absence of a value
null = Literal(value="NULL")
# and the default value of a column
default = Literal(value="DEFAULT")


# end of file
