# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts


# companies
class Company(contacts.db.table, id="companies"):
    """
    The companies in the contact list
    """

    # the rows are told apart by their key
    owners = ()

    # the key
    id = contacts.db.str().primary()
    # and the name
    name = contacts.db.str().notNull()


# end of file
