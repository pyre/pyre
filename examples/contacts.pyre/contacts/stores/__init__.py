# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The places a contact list is kept
"""

# the postgres cluster a contact list lives in
from .Cluster import Cluster as cluster

# a database in a postgres cluster of its own
from .Postgres import Postgres as postgres

# and a sqlite file
from .SQLite import SQLite as sqlite

# end of file
