# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# the base of tables
from ..schema.Table import Table

# and the types of their columns
from ..schema.Measure import Measure


class Version(Table, id="pyre_versions"):
    """
    The version of the tables of each history a database holds, and when they got there
    """

    # the name of the history
    history = Measure.str().primary()
    history.doc = "the name of the history of the tables"

    # the version its tables are at
    version = Measure.int().notNull()
    version.doc = "the version the tables of the history are at"

    # and when they got there
    reached = Measure.timestamp(timezone=True).notNull()
    reached.doc = "when the tables of the history reached their version"


# end of file
