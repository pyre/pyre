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


# end of file
