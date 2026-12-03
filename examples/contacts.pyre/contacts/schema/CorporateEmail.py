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
from .Company import Company


# the email addresses of companies
class CorporateEmail(Email, id="corporate_email"):
    """
    The email addresses of companies
    """

    # the entries are told apart by whose they are
    owners = ("company",)

    # whose address it is
    company = contacts.db.reference(key=Company.id).notNull()


# end of file
