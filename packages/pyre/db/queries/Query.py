# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from ... import records

# metaclass
from .Selector import Selector


# declaration
class Query(records.record, hidden=True, metaclass=Selector):
    """
    Base class for describing database queries
    """

    # public data
    where = None  # retrieve only rows that satisfy this expression
    order = None  # control over the sorting order of the results
    group = None  # aggregate the results using the distinct values of this column
    having = None  # retrieve only the groups that satisfy this expression
    distinct = False  # retrieve each distinct row once
    joins = None  # the tables joined to the others, and how

    # metaclass decorations; treat as read-only
    pyre_tables = {}  # a map of local names to referenced tables
    pyre_aliases = {}  # a map of local names to the tables that stand for them in declarations

    # interface
    @classmethod
    def pyre_namesTable(cls, table):
        """
        Check whether {table} is one of my tables, under its own name or the name of an alias
        """
        # look up the table i know by its name
        mine = cls.pyre_tables.get(table.pyre_name)
        # it is mine when i know a table by that name, and {table} is that one or stands for it
        return mine is not None and issubclass(table, mine)


# end of file
