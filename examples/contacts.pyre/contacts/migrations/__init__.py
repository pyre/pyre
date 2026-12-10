# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The history of the tables of the contact list: the steps that took them from their first version
to the current one, one module for each version past the first, named after it
"""

# externals
import sys

# support
import contacts

# the history, with the steps in this package
history = contacts.db.migrations.history(
    name="contacts",
    tables=contacts.schema.tables,
    steps=contacts.db.migrations.steps(sys.modules[__name__]),
)


# end of file
