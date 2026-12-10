# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts


# people
class Person(contacts.db.table, id="people"):
    """
    The people in the contact list
    """

    # the rows are told apart by their key
    owners = ()

    # the key
    id = contacts.db.str().primary()
    # and the name
    name = contacts.db.str().notNull()


# people are found by their name
Person.pyre_index(Person.name)

# end of file
