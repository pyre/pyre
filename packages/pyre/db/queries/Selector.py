# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from ... import records


# declaration
class Selector(records.templater):
    """
    Metaclass that inspects a query declaration and collects the information necessary to build
    the corresponding SELECT expressions
    """

    # types
    from ..schema.Schemer import Schemer as pyre_schemer
    from ..schema.FieldReference import FieldReference as fieldReference

    # the strategy that builds the rows of a query, which take their values from the columns
    # the server sent, derivations included; it replaces both strategies of the records
    from ..schema.Verbatim import Verbatim as pyre_extractor
    from ..schema.Verbatim import Verbatim as pyre_evaluator

    # data
    # clauses that can't be used as fields
    pyre_reserved = {"where", "group", "having", "order", "joins"}

    # meta-methods
    @classmethod
    def __prepare__(cls, name, bases, hidden=False, **kwds):
        """
        Build an attribute table that contains the local table aliases
        """
        # chain up
        attributes = super().__prepare__(name, bases, **kwds)
        # if this is an internal class
        if hidden:
            # do no more
            return attributes

        # go through the bases, the nearest last, to make the aliases of ancestor queries
        # available in the local scope of the class declaration, so users don't have to stand on
        # their head to get access to them
        for base in reversed(bases):
            # skip bases that are not queries
            if not isinstance(base, cls):
                # by moving on
                continue
            # queries contribute the tables that stand for their aliases to my attributes
            attributes.update(base.pyre_aliases)

        # storage for the tables my aliases refer to
        tables = {}
        # and for the tables that stand for them in my declaration
        aliases = {}

        # look through the {kwds} for table aliases, which take precedence over the inherited ones
        for name, value in kwds.items():
            # if {value} is a table
            if isinstance(value, cls.pyre_schemer):
                # derive a new table from it
                alias = cls.pyre_schemer(name, (value,), {})
                # save the table the alias refers to
                tables[name] = value
                # and the alias
                aliases[name] = alias
                # and make it accessible as an attribute
                attributes[name] = alias

        # prime the tables
        attributes["pyre_tables"] = tables
        # and the aliases
        attributes["pyre_aliases"] = aliases

        # return the attribute container
        return attributes

    def __new__(cls, name, bases, attributes, hidden=False, **kwds):
        # chain up
        query = super().__new__(cls, name, bases, attributes, **kwds)
        # if this is an internal class
        if hidden:
            # do no more
            return query

        # pile of tables referenced by this query
        tables = {}
        # and of the tables that stand for them in declarations
        aliases = {}

        # go through the superclasses
        for base in reversed(query.__mro__):
            # narrow the search down to queries
            if not isinstance(base, cls):
                # by moving on
                continue
            # collect the table references
            tables.update(base.pyre_tables)
            # and the aliases
            aliases.update(base.pyre_aliases)

        # record the referenced tables
        query.pyre_tables = tables
        # and their aliases
        query.pyre_aliases = aliases

        # all done
        return query

    def __init__(self, name, bases, attributes, **kwds):
        # chain up, which builds the generators of my rows
        super().__init__(name, bases, attributes, **kwds)
        # my rows take their values as they are, so the rows read from a server are like the rest
        self.pyre_storedTuple = self.pyre_immutableTuple
        # all done
        return


# end of file
