# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The step to version 2 of the tables of the contact list: people are found by their name
"""

# support
import contacts


# the people, as far as this step needs them
class Person(contacts.db.table, id="people"):
    """
    The people in the contact list, as this step leaves them
    """

    # the name
    name = contacts.db.str().notNull()


# people are found by their name
Person.pyre_index(Person.name)


# the changes, in order
operations = (
    # index the people by their name
    contacts.db.migrations.createIndex(table=Person, name="people_name_index"),
)


# end of file
