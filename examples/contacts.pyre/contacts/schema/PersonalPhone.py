# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .PhoneNumber import PhoneNumber

# and the table i refer to
from .Person import Person


# the telephone numbers of people
class PersonalPhone(PhoneNumber, id="personal_phone"):
    """
    The telephone numbers of people
    """

    # the entries are told apart by whose they are
    owners = ("person",)

    # whose number it is
    person = contacts.db.reference(key=Person.id).notNull()


# end of file
