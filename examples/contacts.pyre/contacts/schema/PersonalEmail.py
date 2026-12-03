# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .Email import Email

# and the table i refer to
from .Person import Person


# the email addresses of people
class PersonalEmail(Email, id="personal_email"):
    """
    The email addresses of people
    """

    # the entries are told apart by whose they are
    owners = ("person",)

    # whose address it is
    person = contacts.db.reference(key=Person.id).notNull()


# end of file
