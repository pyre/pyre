# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# the nodes of the algebra of the fields
from ... import descriptors

# the expressions whose values only the server decides
from .ServerSide import ServerSide

# the metaclass of queries, whose rows may supply the values of a test of membership
from .Selector import Selector


# unary expressions
class UnaryPostfix(ServerSide, descriptors.stem.operator):
    """
    The base class of the expressions that apply an operator to the operand that precedes it

    A postfix expression is a node of the algebra of the fields: its one operand is the
    expression the operator applies to, so it combines with others through {&} and {|}, and
    takes part in projections like any other expression
    """

    # public data
    @property
    def operand(self):
        """
        The expression the operator applies to
        """
        # it is my one operand
        (operand,) = self.operands
        # hand it off
        return operand

    # meta-methods
    def __init__(self, operand, **kwds):
        # chain up, with the expression as my one operand, and the refusal to decide it in python
        # as my evaluator
        super().__init__(evaluator=self.evaluate, operands=(operand,), **kwds)
        # all done
        return


class IsNull(UnaryPostfix):
    """
    The test of whether the field reference {operand} is {NULL}
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "a test for NULL"

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am a test of whether my operand is {NULL}
        """
        # ask for my handler
        return authority._pyre_onIsNull(node=self, **kwds)


class IsNotNull(UnaryPostfix):
    """
    The test of whether the field reference {operand} is anything but {NULL}
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "a test for anything but NULL"

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am a test of whether my operand is anything but {NULL}
        """
        # ask for my handler
        return authority._pyre_onIsNotNull(node=self, **kwds)


# the negation of a predicate
class Negation(ServerSide, descriptors.stem.operator):
    """
    The negation of the predicate {predicate}

    A negation is a node of the algebra of the fields, whose one operand is the predicate it
    negates, so it combines with others through {&} and {|}
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "a negation"

    @property
    def predicate(self):
        """
        The predicate i negate
        """
        # it is my one operand
        (predicate,) = self.operands
        # hand it off
        return predicate

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am the negation of a predicate
        """
        # ask for my handler
        return authority._pyre_onNegation(node=self, **kwds)

    # meta-methods
    def __init__(self, predicate, **kwds):
        # chain up, with the predicate as my one operand, and the refusal to decide it in python
        # as my evaluator
        super().__init__(evaluator=self.evaluate, operands=(predicate,), **kwds)
        # all done
        return


# membership
class IsIn(ServerSide, descriptors.stem.operator):
    """
    The test of whether the field reference {field} holds one of {values}: a sequence of values,
    or a query of one column, whose rows supply them

    A test of membership is a node of the algebra of the fields, whose one operand is the field,
    so it combines with others through {&} and {|}
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "a test of membership"

    @property
    def field(self):
        """
        The field whose value is tested
        """
        # it is my one operand
        (field,) = self.operands
        # hand it off
        return field

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am a test of membership
        """
        # ask for my handler
        return authority._pyre_onIsIn(node=self, **kwds)

    # meta-methods
    def __init__(self, field, values, **kwds):
        # chain up, with the field as my one operand, and the refusal to decide it in python as
        # my evaluator
        super().__init__(evaluator=self.evaluate, operands=(field,), **kwds)
        # a query supplies its values when the statement runs
        if isinstance(values, Selector):
            # so keep it as it is
            self.values = values
        # the others are read once, so that a generator gives its values to every rendering of me
        else:
            # and kept in order
            self.values = tuple(values)
        # all done
        return


# some built-in functions
class Cast(ServerSide, descriptors.stem.operator):
    """
    The conversion of the value of a field to another type

    A cast is a node of the algebra of the fields: its one operand is the field, and it takes
    part in projections and comparisons like any other expression
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "a conversion"

    # interface
    def coerce(self, value, **kwds):
        """
        Convert {value} to my target type
        """
        # my target type knows
        return self.targetType.coerce(value=value, **kwds)

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am a conversion
        """
        # ask for my handler
        return authority._pyre_onCast(node=self, **kwds)

    # meta-methods
    def __init__(self, field, targetType, **kwds):
        # chain up, with the field as my one operand, and the refusal to convert it in python as
        # my evaluator
        super().__init__(evaluator=self.evaluate, operands=(field,), **kwds)
        # save the target type
        self.targetType = targetType
        # all done
        return


# some built-in operators
class Like(ServerSide, descriptors.stem.operator):
    """
    The match of a field against a pattern, in which a backslash escapes the wildcards

    A match is a node of the algebra of the fields, whose one operand is the field, so it
    combines with others through {&} and {|}
    """

    # public data
    # what i compute, as the report of an evaluation names it
    meaning = "a match against a pattern"
    escape = "\\"  # the character that escapes the wildcards in my pattern

    @property
    def field(self):
        """
        The field whose value is matched
        """
        # it is my one operand
        (field,) = self.operands
        # hand it off
        return field

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am the match of a field against a pattern
        """
        # ask for my handler
        return authority._pyre_onLike(node=self, **kwds)

    # meta-methods
    def __init__(self, field, pattern, **kwds):
        # chain up, with the field as my one operand, and the refusal to decide it in python as
        # my evaluator
        super().__init__(evaluator=self.evaluate, operands=(field,), **kwds)
        # save the pattern
        self.pattern = pattern
        # all done
        return


# end of file
