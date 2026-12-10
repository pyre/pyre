# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
A contact manager: people, companies, the ways to reach them, the roles people play in
companies, and the products companies sell, kept in a database that is made, filled from csv
files, and reported on from the command line
"""

# import and publish pyre symbols
from pyre import (
    # protocols, components, traits, and their infrastructure
    properties,
    protocol,
    component,
    foundry,
    # decorators
    export,
    provides,
    # the manager of the pyre runtime
    executive,
    # relational databases
    db,
    # records, and reading them from csv files
    records,
    # the types of values, and the constraints on them
    schemata,
    constraints,
    # shells
    action,
    command,
    panel,
    plexus,
    # miscellaneous
    primitives,
)

# register the package with the framework
package = executive.registerPackage(name="contacts", file=__file__)


# publish the local modules
# the schema
from . import schema

# the requirements of the parts
from . import protocols

# where the contact list is kept
from . import stores

# the history of the tables
from . import migrations

# the contact list
from .Book import Book as book

# the user interfaces
from . import shells
from . import cli

# end of file
