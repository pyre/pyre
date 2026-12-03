# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .Location import Location

# and the table i refer to
from .Person import Person


# the postal addresses of people
class PersonalLocation(Location, id="personal_locations"):
    """
    The postal addresses of people
    """

    # the entries are told apart by whose they are
    owners = ("person",)

    # whose address it is
    person = contacts.db.reference(key=Person.id).notNull()


# end of file
