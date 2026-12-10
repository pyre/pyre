# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The changes of the tables of a database from one version of their declarations to the next, and
what a server says about the tables it holds
"""

# the tables of a database, under a name, with the steps that took them to their version
from .History import History as history

# the steps of a history, collected from a package with a module for each version
from .steps import steps

# the record of the versions a database holds
from .Version import Version as version

# the ways the tables of a database differ from their declarations
from .Difference import Difference as difference

# and the step that would close the gap
from .Draft import Draft as draft

# the operations of a step: tables
from .CreateTable import CreateTable as createTable
from .DropTable import DropTable as dropTable

# columns
from .AddColumn import AddColumn as addColumn
from .DropColumn import DropColumn as dropColumn
from .RenameColumn import RenameColumn as renameColumn

# constraints
from .AddUnique import AddUnique as addUnique
from .AddReference import AddReference as addReference
from .AddCheck import AddCheck as addCheck
from .DropConstraint import DropConstraint as dropConstraint

# indexes
from .CreateIndex import CreateIndex as createIndex
from .DropIndex import DropIndex as dropIndex

# and what the operations cannot say: statements written by hand
from .Statement import Statement as statement

# and functions of the application
from .Procedure import Procedure as procedure

# a table as a server holds it
from .Layout import Layout as layout

# its columns
from .Column import Column as column

# its constraints
from .Constraint import Constraint as constraint

# and the indexes that enforce none of them
from .Index import Index as index

# end of file
